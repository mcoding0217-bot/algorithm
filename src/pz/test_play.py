"""게임을 진짜 파이게임 제로에서 스스로 해 보며 이기기, 지기, 다시 하기가 되는지 확인한다."""
import random, sys
from collections import deque
from test import Real, load
dt = 1 / 60; ok = lambda n, c: (print(n, "됨" if c else "안 됨"), c or BAD.append(n)); BAD = []
new = lambda n, seed=1: (random.seed(seed), Real(load.programs(n)[-1]["code"]))[1]
sp = [["kd", "SPACE", ""], ["ku", "SPACE"]]
def until(r, f, act=lambda i: [], n=12000):
    for i in range(n):
        if f(): return i
        r.step(dt, act(i))
    return None
held = set()
def steer(r, who, tx, m=8):        # 왼쪽, 오른쪽 키로 tx까지 간다
    want = "LEFT" if who.x > tx + m else "RIGHT" if who.x < tx - m else None; ev = []
    for k in list(held):
        if k != want: held.discard(k); ev.append(["ku", k])
    if want and want not in held: held.add(want); ev.append(["kd", want, ""])
    return ev
ONLY = set(sys.argv[1:]) or set("123456")
if "1" in ONLY:
    r = new("pzgame1"); g = r.g
    def av(i): b, a = g["bomb"], g["apple"]; return steer(r, g["basket"], a.x if not (b.y > 200 and abs(b.x - a.x) < 80) else (a.x + 150 if a.x < 300 else a.x - 150))
    until(r, lambda: g["state"] == "end", av); ok(f"과일 받기: 시간 끝 (점수 {g['score']}, 하트 {g['life']})", g["time_left"] == 0 and g["score"] > 5)
    r.step(dt, sp); ok("과일 받기: 다시 하기", g["state"] == "play" and g["time_left"] == 30 and g["score"] == 0)
    held.clear(); r = new("pzgame1"); g = r.g; until(r, lambda: g["state"] == "end", lambda i: steer(r, g["basket"], g["bomb"].x)); ok("과일 받기: 하트 0이면 끝", g["life"] == 0 and g["time_left"] > 0)
if "2" in ONLY:
    r = new("pzgame2"); g = r.g; hit = lambda i: [["md", int(g["mole"].x), int(g["mole"].y), "LEFT"]] if i % 9 == 0 else []
    until(r, lambda: g["time_left"] == 0, hit); s = g["score"]; [r.step(dt, hit(i)) for i in range(90)]; ok(f"두더지: 끝나면 점수 그대로 (점수 {s}, 간격 {g['wait']:.2f})", s > 15 and g["score"] == s)
    r.step(dt, sp); a = g["score"], g["time_left"]; until(r, lambda: g["time_left"] == 0, hit); ok(f"두더지: 다시 하기 (점수 {g['score']})", a == (0, 20) and abs(g["score"] - s) < 5)
if "3" in ONLY:
    held.clear(); r = new("pzgame3"); g = r.g; jump = lambda i: sp if g["dino"].bottom >= 320 and 0 < g["cactus"].left - g["dino"].right < g["speed"] * 9 else []
    until(r, lambda: g["state"] == "end" or g["score"] >= 25, jump); ok(f"공룡: 선인장 넘기 (점수 {g['score']}, 빠르기 {g['speed']:.1f})", g["score"] >= 15)
    until(r, lambda: g["state"] == "end"); ok("공룡: 부딪히면 끝", g["dino"].image == "dino_hit"); r.step(dt, sp); [r.step(dt, []) for _ in range(30)]; ok("공룡: 다시 하기", g["state"] == "play" and g["score"] == 0 and g["dino"].image != "dino_hit")
if "4" in ONLY:
    wins = 0; most = [0]; T = []
    for seed in range(6):
        r = new("pzgame4", seed); g = r.g; rnd = random.Random(seed); off = [0]; run = [0]
        def follow(i):
            b = g["ball"]
            if i % 50 == 0: off[0] = rnd.randint(-44, 44)
            run[0] = run[0] + 1 if b.left < 0 or b.right > 600 else 0; most[0] = max(most[0], run[0])
            return [["mm", max(0, min(599, b.centerx + off[0])), 380, 0, 0, []]]
        t = until(r, lambda: g["state"] != "play", follow, 20000); wins += g["state"] == "win"; T.append(t and round(t / 60))
    ok(f"벽돌 깨기: 이기기 {wins}/6판 (초 {T}, 벽에 낀 프레임 최대 {most[0]})", wins and most[0] <= 1)
    r.step(dt, [["md", 300, 200, "LEFT"]]); ok("벽돌 깨기: 다시 하기", g["state"] == "play" and len(g["bricks"]) == 40)
    until(r, lambda: g["state"] == "end", lambda i: [["mm", 0 if g["ball"].x > 300 else 599, 380, 0, 0, []]]); ok("벽돌 깨기: 놓치면 끝", g["state"] == "end")
if "5" in ONLY:
    held.clear(); r = new("pzgame5"); g = r.g
    def shoot(i): u = max(g["ufos"], key=lambda u: u.y, default=None); return (steer(r, g["ship"], u.x) if u else []) + (sp if i % 15 == 0 else [])
    until(r, lambda: g["score"] >= 40 or g["life"] == 0, shoot); ok(f"우주 전투: 막기 (점수 {g['score']}, 하트 {g['life']})", g["score"] >= 30)
    until(r, lambda: g["life"] == 0); ok("우주 전투: 세 번 놓치면 끝", True); r.step(dt, sp); [r.step(dt, []) for _ in range(120)]; ok("우주 전투: 다시 하기", g["life"] == 3 and g["score"] == 0 and len(g["ufos"]) <= 3)
if "6" in ONLY:
    r = new("pzgame6"); g = r.g; DIR = {(-1, 0): "UP", (1, 0): "DOWN", (0, -1): "LEFT", (0, 1): "RIGHT"}; from test_maze import solve
    turn = [[]]                         # 유령이 움직이는 사이마다 할 걸음
    for a in solve(1)[1]: turn.append([]) if a == 0 else turn[-1].append(DIR[a])
    at = [-1, None, 0]                  # 몇 번째 사이, 유령 자리, 지난 프레임
    def maze(i):
        s = g["ghost_column"], g["ghost_dir"]
        if s != at[1]: at[:] = [at[0] + 1, s, 0]
        at[2] += 1; return [e for k in turn[at[0]] for e in (["kd", k, ""], ["ku", k])] if at[2] == 10 and at[0] < len(turn) else []
    t = until(r, lambda: g["win"], maze, 1500); ok(f"미로: 탈출 ({t and round(t / 60)}초, {g['steps']}걸음)", g["win"])
print("안 된 것", BAD)
