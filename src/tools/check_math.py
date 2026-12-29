"""이산수학 확인문제 점검: src/checks/math*.txt의 "> v:" 식을 계산해 정답과 같은지 본다. 식이 "-"이면 사람이 확인한 문제. 쓰는 법: py src/tools/check_math.py [번호...]"""
import sys, re, pathlib, collections
from itertools import permutations as P, combinations as C, product as X
from math import gcd, lcm, isqrt, factorial, comb, prod
from fractions import Fraction as F
sys.stdout.reconfigure(encoding="utf-8")
D = lambda n: [d for d in range(1, n + 1) if n % d == 0]
prime = lambda n: len(D(n)) == 2
ds = lambda n: sum(map(int, str(n)))
R = lambda a, b: range(a, b + 1)
def fib(n, a=1, b=2):
    for _ in range(n - 1): a, b = b, a + b
    return a
def rec(n, take, last=True):      # 돌 n개를 보고 있는 사람이 이기는가
    w = [not last]
    for i in R(1, n): w.append(any(k <= i and not w[i - k] for k in take))
    return w[n]
def bfs(s, t, nx):
    d = {s: 0}; q = collections.deque([s])
    while q:
        x = q.popleft()
        if x == t: return d[x]
        for y in nx(x):
            if y not in d: d[y] = d[x] + 1; q.append(y)
def grid(w, h, bad=()):           # 바둑판 길의 수. bad는 막힌 교차점 (가로, 세로)
    g = {}
    for y in R(0, h):
        for x in R(0, w): g[x, y] = 0 if (x, y) in bad else 1 if x == y == 0 else g.get((x - 1, y), 0) + g.get((x, y - 1), 0)
    return g[w, h]
def E(s): return [(int(a), int(b), int(c or 1)) for a, b, c in re.findall(r"(\d+)-(\d+)(?::(\d+))?", s)]
def sp(s, a, b, two=True):        # 가장 짧은 거리
    d = {a: 0}
    for _ in range(20):
        for u, v, w in E(s):
            for x, y in ((u, v), (v, u))[:2 if two else 1]:
                if x in d and d[x] + w < d.get(y, 10**9): d[y] = d[x] + w
    return d[b]
def mst(s):
    p = {}; f = lambda x: x if p.setdefault(x, x) == x else f(p[x]); t = 0
    for w, a, b in sorted((w, a, b) for a, b, w in E(s)):
        if f(a) != f(b): p[f(a)] = f(b); t += w
    return t
def deg(s): return collections.Counter(x for a, b, _ in E(s) for x in (a, b))
def color(s):
    V = sorted(deg(s)); return next(k for k in R(1, 9) if any(all(c[V.index(a)] != c[V.index(b)] for a, b, _ in E(s)) for c in X(range(k), repeat=len(V))))
def match(cond, opts): return "|".join(o for o in opts if cond(o))
def post(pre, ino): return "" if not pre else post(pre[1:ino.index(pre[0]) + 1], ino[:ino.index(pre[0])]) + post(pre[ino.index(pre[0]) + 1:], ino[ino.index(pre[0]) + 1:]) + pre[0]
def loop(f, x, n):
    for _ in range(n): x = f(x)
    return x
def caesar(s, k): return "".join(chr((ord(c) - 65 + k) % 26 + 65) for c in s)
def cost(n, packs):
    d = [0] + [10**9] * n
    for i in R(1, n): d[i] = min(d[i - k] + v for k, v in packs if k <= i)
    return d[n]
def ht(a, b):                      # 위아래가 x, 2x인 트리에서 두 칸의 거리
    k = 0
    while a != b: a, b = (a >> 1, b) if a > b else (a, b >> 1); k += 1
    return k
def paths(s, a, b): return 1 if a == b else sum(paths(s, v, b) for u, v, _ in E(s) if u == a)
def reach(s, a, n=99, two=False):  # a에서 선을 n개까지 지나 갈 수 있는 점의 수 (a는 뺀다)
    S = {a}
    for _ in range(n): S |= {v for u, v, _ in E(s) if u in S} | ({u for u, v, _ in E(s) if v in S} if two else set())
    return len(S) - 1
def fin(s, t):                    # 함께 할 때 모두 끝나는 시각. t[i]는 i+1번 일의 시간
    f = lambda i: t[i - 1] + max([0] + [f(u) for u, v, _ in E(s) if v == i])
    return max(f(i + 1) for i in range(len(t)))
def night(T):                     # 밤에 다리 건너기
    import heapq
    T = tuple(T); I = frozenset(range(len(T))); q = [(0, 0, sorted(I), 0)]; seen = set(); n = 0
    while q:
        d, _, L, s = heapq.heappop(q); L = frozenset(L)
        if not L: return d
        if (L, s) in seen: continue
        seen.add((L, s)); H = I - L if s else L
        for k in (1, 2):
            for g in C(sorted(H), k): n += 1; heapq.heappush(q, (d + max(T[i] for i in g), n, sorted(L | set(g) if s else L - set(g)), 1 - s))
def pour(a, b, t):                # 물통 두 개로 t리터를 만드는 가장 적은 횟수
    nx = lambda s: [(a, s[1]), (s[0], b), (0, s[1]), (s[0], 0), (s[0] - min(s[0], b - s[1]), s[1] + min(s[0], b - s[1])), (s[0] + min(s[1], a - s[0]), s[1] - min(s[1], a - s[0]))]
    return min(x for x in [bfs((0, 0), (t, y), nx) for y in R(0, b)] + [bfs((0, 0), (y, t), nx) for y in R(0, a)] if x is not None)
def pre(ino, pos): return "" if not pos else pos[-1] + pre(ino[:ino.index(pos[-1])], pos[:ino.index(pos[-1])]) + pre(ino[ino.index(pos[-1]) + 1:], pos[ino.index(pos[-1]):-1])
def cut(s, a, b):                 # a에서 b로 못 가게 끊는 가장 싼 값
    V = sorted(deg(s)); O = [v for v in V if v not in (a, b)]
    return min(sum(w for u, v, w in E(s) if (u in S) != (v in S)) for k in R(0, len(O)) for c in C(O, k) for S in [{a, *c}])
def rem(t): return max((abs(t[i] - t[i + 1]) + rem(t[:i] + t[i + 2:]) for i in range(len(t) - 1)), default=0)
def ends(s): return max([s[0] + ends(s[1:]), s[-1] + ends(s[:-1])]) if s else ""
if __name__ == "__main__":
    bad = 0
    for no in sys.argv[1:] or R(1, 12):
        B = (pathlib.Path(__file__).resolve().parents[1] / "checks" / f"math{no}.txt").read_text(encoding="utf-8").strip().split("\n---\n"); hand = 0; K = collections.Counter(); qs = set()
        for i, b in enumerate(B, 1):
            m = dict(l[2:].split(": ", 1) for l in b.split("\n") if l.startswith("> ")); a = m["ans"]; K[b[0]] += 1
            if b[0] == "c":
                o = m["opt"].split(" ;; "); a = o[int(a) - 1]
                if len(set(o)) != len(o): print(no, i, "같은 보기", o); bad += 1
                K["자리" + m["ans"]] += 1
            if b in qs: print(no, i, "같은 문제"); bad += 1
            qs.add(b)
            if m["v"] == "-": hand += 1; continue
            try: v = eval(m["v"])
            except Exception as e: v = repr(e)
            for g in re.findall(r"'([\d:\- ]+-[\d:\- ]+)'", m["v"]):
                if "'" + g + "'" not in m.get("pic", ""): print(no, i, "그림과 식이 달라요"); bad += 1
            u = lambda s: re.sub(r"(?<=\d)[가-힣]+$", "", re.sub(r"[\s,]", "", str(s)))
            if u(v) != u(a): print(no, i, "정답", a, "계산", v, "|", b.split("\n")[0]); bad += 1
        print(f"확인문제 {no}: {len(B)}문제, 사람이 확인할 것 {hand}개", dict(K))
    print("틀린 것", bad)
