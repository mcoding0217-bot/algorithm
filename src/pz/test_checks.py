"""파이게임 제로 확인문제의 답을 진짜 파이게임 제로로 실행해 확인한다. "> test: " 줄은 ;;로 나눈 점검 식이고 맨 끝 값이 답(o)이거나 참(f, e)이어야 한다."""
import contextlib, io, re, sys, threading, _thread
from test import Real, R, SDL, pygame, pgzero, PB
pgzero.loaders.set_root(str(R / "pgzero")); C = lambda n: tuple(pygame.Color(n))[:3]
def play(code, test, late=False):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        r = Real("WIDTH=600\nHEIGHT=400\nimport random\nrandom.seed(3)\n" + ("def draw():\n    " + code if code.startswith("screen.draw") else code) + "\n")
        def px(x, y): r.d(); return tuple(pygame.display.get_surface().get_at((x, y)))[:3]
        def up(n):
            for _ in range(n): r.u(1 / 60) if r.u else None
        env = dict(px=px, C=C, up=up, wait=lambda s: [PB.clock.clock.tick(1 / 60) for _ in range(round(s * 60))], click=lambda x, y: r.step(0, [["md", x, y, "LEFT"]]) if 0 else ev(["md", x, y, "LEFT"]),
                   move=lambda x, y: ev(["mm", x, y, 0, 0]), key=lambda k: (ev(["kd", k]), ev(["ku", k])), hold=lambda k: ev(["kd", k]), out=lambda: buf.getvalue().strip())
        def ev(e):
            u, r.u, d, r.d = r.u, None, r.d, lambda: None; r.step(0, [e]); r.u, r.d = u, d
        res = None; steps = test.split(" ;; ") if test else []
        for s in steps: res = eval(s, r.g | env) if s != steps[-1] else eval(s, {**r.g, **env})
    return res if test else buf.getvalue().strip()
bad = n = 0
for no in "1234":
    qs = (R / f"src/checks/pz{no}.txt").read_text(encoding="utf-8").strip().split("\n---\n"); kinds = {}
    for i, b in enumerate(qs, 1):
        ls = b.split("\n"); t = ls[0][0]; m = dict(l[2:].split(": ", 1) for l in ls[1:] if l.startswith("> ")); c = "\n".join(l for l in ls[1:] if not l.startswith("> ")); T = m.get("test"); kinds[t] = kinds.get(t, 0) + 1; o = m.get("out", "").replace("\\n", "\n"); msg = []
        try:
            if t == "f":
                assert c.count("____") == 1
                for a in m["ans"].split(" ;; "):
                    v = play(c.replace("____", a), T); n += 1
                    if (v is not True) if T else (v != o): msg.append((a, v))
            elif t == "o":
                v = play(c, T); n += 1
                if str(v) != m["ans"]: msg.append((m["ans"], v))
            elif t == "e" and T:
                k, fix = m["ans"].split(" ;; "); L = c.split("\n"); ind = re.match(" *", L[int(k) - 1])[0]
                try: v = "안 돌림" if "while True" in c else play(c, T)
                except (Exception, SyntaxError) as e: v = "오류"
                if v is True: msg.append("틀린 코드인데 맞음")
                L[int(k) - 1] = ind + fix; v = play("\n".join(L), T); n += 1
                if v is not True: msg.append((fix, v))
            elif t == "c": assert 1 <= int(m["ans"]) <= len(m["opt"].split(" ;; "))
            if t != "c" and not T and t != "o" and not o: msg.append("점검 없음")
        except Exception as e: msg.append(f"{type(e).__name__}: {e}")
        if msg: bad += 1; print(no, i, t, msg)
    print(f"확인문제 {no}: {len(qs)}문제 {kinds}")
print("돌려 본 것", n, "문제점", bad)
