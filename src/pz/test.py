"""수업에 실린 게임을 진짜 파이게임 제로와 브라우저용 엔진(engine.py)에서 똑같은 입력으로 돌려 매 프레임 비교한다.
py src/pz/test.py [이름...]  (창은 뜨지 않는다. pgzero 1.2.1이 있어야 한다)"""
import json, os, pathlib, random, struct, sys, types
os.environ.update(SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy", PYGAME_HIDE_SUPPORT_PROMPT="1")
sys.stdout.reconfigure(encoding="utf-8"); D = pathlib.Path(__file__).resolve().parent; R = D.parents[1]; sys.path.insert(0, str(D))
import load, pygame, pgzero.game, pgzero.loaders, pgzero.clock, pgzero.screen, pgzero.animation, pgzero.keyboard, pgzero.builtins as PB
from pgzero.runner import prepare_mod
BUILT = set(dir(PB)) | {"screen", "random", "pgzrun", "TITLE", "quit"}
SHOT = pathlib.Path(os.environ["SHOT"]) if "SHOT" in os.environ else None
size = lambda f: struct.unpack(">II", f.read_bytes()[16:24])
PRE = "IMAGES=%r\nCOLORS=%r\nSOUNDS=%r\n" % ({f.stem: size(f) for f in sorted((R / "pgzero/images").glob("*.png"))}, json.loads((D / "colors.json").read_text()), [f.stem for f in sorted((R / "pgzero/sounds").glob("*.wav"))])
ENG = compile(PRE + (D / "engine.py").read_text(encoding="utf-8"), "engine.py", "exec")
pygame.mixer.pre_init(22050, -16, 2, 1024); pygame.init()
SDL = {"LEFT": pygame.K_LEFT, "RIGHT": pygame.K_RIGHT, "UP": pygame.K_UP, "DOWN": pygame.K_DOWN, "SPACE": pygame.K_SPACE, "R": pygame.K_r, "K_1": pygame.K_1, "K_4": pygame.K_4}
def script(name, n, rnd):            # 프레임마다의 입력. 한 번 정해서 두 쪽에 똑같이 넣는다
    held, out, x, y = set(), [], 300, 200
    for i in range(n):
        ev = []
        if i % 7 == 3:
            k = rnd.choice(list(SDL)[:5] + ["SPACE", "R", "K_1", "K_4"])
            if k in held: held.discard(k); ev.append(["ku", k])
            else: held.add(k); ev.append(["kd", k, ""])
        if i % 5 == 1: nx, ny = rnd.randint(0, 599), rnd.randint(0, 399); ev.append(["mm", nx, ny, nx - x, ny - y, []]); x, y = nx, ny
        if i % 11 == 4: ev += [["md", x, y, rnd.choice(["LEFT", "RIGHT"])]]
        if i % 11 == 6: ev += [["mu", x, y, "LEFT"]]
        out.append(ev)
    return out
def snap(g):
    def v(x):
        if isinstance(x, type): return None
        if hasattr(x, "colliderect") and hasattr(x, "image"): return ("A", x.image, *(round(q, 5) for q in (*x.pos, x.left, x.top, x.width, x.height, x.angle)))
        if hasattr(x, "colliderect"): return ("R", *(round(q, 5) for q in x))
        if isinstance(x, (list, tuple)): return tuple(map(v, x))
        return x if isinstance(x, (int, float, str, bool)) else None
    return {k: v(x) for k, x in g.items() if not k.startswith("__") and k not in BUILT and v(x) is not None}
class Real:
    def __init__(self, code):
        PB.clock.clock.__init__(); pgzero.animation.Animation.animations.clear(); pgzero.animation.Animation._animation_dict.clear(); pgzero.keyboard.Keyboard._pressed.clear()
        m = types.ModuleType("game"); m.__file__ = str(R / "pgzero/game.py"); prepare_mod(m); run = types.ModuleType("pgzrun"); run.go = lambda: None; sys.modules["pgzrun"] = run
        self.g = m.__dict__; exec(compile(code, "game.py", "exec"), self.g)
        self.G = G = pgzero.game.PGZeroGame(m); G.reinit_screen(); self.u = G.get_update_func(); self.d = G.get_draw_func(); G.load_handlers()
    def step(self, dt, evs):
        for k, *a in evs:
            if k in ("kd", "ku"):
                e = pygame.event.Event(pygame.KEYDOWN if k == "kd" else pygame.KEYUP, key=SDL[a[0]], mod=0, unicode=""); (self.G.keyboard._press if k == "kd" else self.G.keyboard._release)(SDL[a[0]])
            elif k == "mm": e = pygame.event.Event(pygame.MOUSEMOTION, pos=(a[0], a[1]), rel=(a[2], a[3]), buttons=(0, 0, 0))
            else: e = pygame.event.Event(pygame.MOUSEBUTTONDOWN if k == "md" else pygame.MOUSEBUTTONUP, pos=(a[0], a[1]), button={"LEFT": 1, "RIGHT": 3}[a[2]])
            self.G.dispatch_event(e)
        PB.clock.clock.tick(dt)
        if self.u: self.u(dt)
        self.d()
class Mine:
    def __init__(self, code):
        self.e = {"__name__": "eng"}; exec(ENG, self.e); r = json.loads(self.e["_start"](code)); assert "err" not in r, r; self.g = self.e["G"]
    def step(self, dt, evs):
        r = json.loads(self.e["_frame"](dt, json.dumps(evs))); assert "err" not in r, r; self.cmds = r["c"]
def run(name, k, p, n=900):
    if SHOT: n = 200
    rnd = random.Random(f"{name}{k}"); evs = script(name, n, rnd); res = []; seen = []
    # 캐릭터를 누르는 입력을 넣으려고 먼저 내 엔진에서 돌리며 누를 곳을 정한다
    random.seed(5); m = Mine(p["code"])
    for i, ev in enumerate(evs):
        for e in ev:
            if e[0] == "md" and i % 2:
                a = [x for x in m.g.values() if isinstance(x, m.e["Actor"])] + [y for x in m.g.values() if isinstance(x, list) for y in x[:3] if isinstance(y, m.e["Actor"])]
                if a: q = rnd.choice(a); e[1], e[2] = int(q.x), int(q.y)
        m.step(1 / 60, ev); res.append(snap(m.g))
    random.seed(5); r = Real(p["code"])
    for i, ev in enumerate(evs):
        r.step(1 / 60, ev); s = snap(r.g)
        if s != res[i]:
            d = {k: (s.get(k), res[i].get(k)) for k in s.keys() | res[i].keys() if s.get(k) != res[i].get(k)}; return f"다름 {i}번째 프레임 (진짜, 엔진): {str(d)[:400]}"
    moved = sum(res[i] != res[i - 1] for i in range(1, n))
    if SHOT: pygame.image.save(pygame.display.get_surface(), str(SHOT / f"{name}_{k}.png")); (SHOT / f"{name}_{k}.json").write_text(json.dumps(m.cmds))
    last = {k: v for k, v in res[-1].items() if isinstance(v, (int, float, str)) and k not in ("WIDTH", "HEIGHT", "GROUND")}
    return f"같음 (바뀐 프레임 {moved}) {last}"
if __name__ == "__main__":
    pgzero.loaders.set_root(str(R / "pgzero")); bad = 0; names = sys.argv[1:] or sorted(f.stem for f in D.glob("pz*.txt"))
    for n in names:
        for k, p in enumerate(load.programs(n), 1):
            try: s = run(n, k, p)
            except Exception as e: s = f"오류 {type(e).__name__}: {e}"
            bad += not s.startswith("같음"); print(n, k, s)
    print("문제", bad)
