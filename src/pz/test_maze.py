"""미로 게임을 유령까지 넣어 끝까지 깰 수 있는지 계산한다. 유령이 한 칸 갈 때 로봇은 많아야 k칸 간다."""
import re, sys
from collections import deque
from load import programs
c = programs("pzgame6")[-1]["code"]; M = re.findall(r'"([# *F]{15})"', c); assert len(M) == 10
gr = int(re.search(r"\(row, column\) == \((\d+), ghost_column\)", c)[1]); g0 = int(re.search(r"^ghost_column = (\d+)", c, re.M)[1])
G = [(r, k) for r in range(10) for k in range(15) if M[r][k] == "*"]
def way(P, s):                       # 온 길을 거꾸로 따라가 걸음을 모은다. 0은 유령이 움직인 때
    o = []
    while P[s]: s, a = P[s]; o.append(a)
    return o[::-1]
def solve(k):
    s = (1, 1, g0, 1, 0, 0); D = {s: 0}; q = deque([s]); best = 0; P = {s: None}
    while q:
        r, x, g, d, m, u = s = q.popleft(); best = max(best, bin(m).count("1"))
        nx = []
        if u < k:
            for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0)):
                if M[r + a][x + b] == "#": continue
                R, X = r + a, x + b; mm = m | (1 << G.index((R, X)) if (R, X) in G else 0)
                if M[R][X] == "F" and mm == 2 ** len(G) - 1: return D[s] * 0.4, way(P, s) + [(a, b)]
                if (R, X) == (gr, g): R = X = 1
                nx.append(((R, X, g, d, mm, u + 1), 0, (a, b)))
        dd = -d if M[gr][g + d] == "#" else d; gg = g + dd
        nx.append(((1, 1, gg, dd, m, 0) if (r, x) == (gr, gg) else (r, x, gg, dd, m, 0), 1, 0))
        for t, w, o in nx:
            if t not in D or D[s] + w < D[t]: D[t] = D[s] + w; P[t] = s, o; (q.append if w else q.appendleft)(t)
    return f"못 깸 (보석 최대 {best}개)", []
if __name__ == "__main__":
    for k in (1, 2, 3): print(f"0.4초에 {k}칸:", solve(k)[0], "초")
