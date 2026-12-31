"""정보올림피아드 2차 모의고사. 회마다 4문제(100점씩). 화면은 1차 2교시(src/koi/code.html, code.js)와 같이 쓴다
f: 답을 구하는 함수, b: 따로 쓴 느리고 단순한 풀이, g: b와 견줄 작은 입력, v: (모든 제약, 부분문제마다의 조건)이 맞는지 보는 함수. b, g, v는 code_test.py만 쓴다
sub: (점수, 조건, 채점 자료를 만드는 함수). 씨앗이 정해져 있어 늘 똑같이 나온다. top은 main 위에 놓는 C++ 코드"""
import importlib.util, itertools, pathlib, random, re
from bisect import bisect_right
P = {}
def prob(key, **k): P[key] = k
J = lambda a: " ".join(map(str, a))
R = random.Random()
ri = lambda a, b: R.randint(a, b)
arr = lambda n, a, b: [ri(a, b) for _ in range(n)]
ints = lambda s: list(map(int, s.split()))
rows = lambda a: "\n".join(map(J, a))
D4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
def grid(s): n, m, *g = s.split(); return int(n), int(m), g
def put(n, m, base, one, w=None):      # base에서 고른 글자로 채우고, one의 글자를 서로 다른 칸에 하나씩 놓는다
    g = [R.choices(base, w)[0] for _ in range(n * m)]
    for c, i in zip(one, R.sample(range(n * m), len(one))): g[i] = c
    return f"{n} {m}\n" + "\n".join("".join(g[i * m:i * m + m]) for i in range(n))
def snake(n, m, a, z):      # 벽 사이로 끝까지 돌아가는 긴 길. a에서 z까지
    g = [["."] * m if i % 2 == 0 else ["#"] * m for i in range(n)]
    for i in range(1, n, 2): g[i][m - 1 if i % 4 == 1 else 0] = "."
    g[0][0] = a; g[n - 1][m - 1 if (n - 1) % 4 == 0 else 0] = z; return g
G = lambda g: f"{len(g)} {len(g[0])}\n" + "\n".join("".join(x) for x in g)
def bfs(g, st, ok):
    d = {p: 0 for p in st}; q = list(st)
    for r, c in q:
        for a, b in D4:
            p = r + a, c + b
            if 0 <= p[0] < len(g) and 0 <= p[1] < len(g[0]) and p not in d and ok(g[p[0]][p[1]]): d[p] = d[r, c] + 1; q.append(p)
    return d
at = lambda g, x: [(r, c) for r, l in enumerate(g) for c, y in enumerate(l) if y == x]

# ---- 1회
def _b(s):
    n, t = s.split(); n = int(n); return min(sum(p) for p in itertools.product((0, 1), repeat=n) if all((int(t[i]) + sum(p[:i + 1])) % 2 == 0 for i in range(n)))
_bits = lambda n, p: f"{n}\n" + "".join("1" if R.random() < p else "0" for _ in range(n))
prob((1, 1), n="복도 전등 끄기", t="규칙 찾기", f=lambda s: ("0" + s.split()[1]).count("01") + ("0" + s.split()[1]).count("10"), b=_b, g=lambda: _bits(ri(1, 8), .5),
 v=lambda s: (lambda n, t: (1 <= n <= 10000 and len(t) == n and set(t) <= set("01"), n <= 3, len(t.strip("0").split("0")) == 1 and "1" in t, True))(int(s.split()[0]), s.split()[1]),
 q="<p>긴 복도에 전등 N개가 한 줄로 있어요. 전등마다 스위치가 하나씩 있는데, 전선이 잘못 이어져서 <b>i번 스위치를 누르면 i번부터 N번까지의 전등이 모두 바뀌어요</b>. 켜진 전등은 꺼지고, 꺼진 전등은 켜져요.</p><p>모든 전등을 끄려면 스위치를 적어도 몇 번 눌러야 하는지 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 전등의 수 N이 주어져요.", "둘째 줄에 1번부터 N번까지 전등의 상태가 공백 없이 주어져요. 1은 켜짐, 0은 꺼짐이에요."], o="스위치를 누르는 횟수의 최솟값을 출력해요.", lim=["1 ≤ N ≤ 10000"],
 sub=[(20, "N ≤ 3", lambda: ["1\n0", "1\n1", "2\n01", "2\n10", "3\n101", "3\n111", "3\n010"]), (30, "켜진 전등이 하나 이상 있고, 켜진 전등은 모두 한 덩어리로 이어져 있어요.", lambda: [f"{a+b+c}\n{'0'*a+'1'*b+'0'*c}" for a, b, c in ((0, 5, 0), (3, 1, 4), (0, 7, 2), (6, 6, 0), (3000, 5000, 2000))]), (50, "추가 조건이 없어요.", lambda: [_bits(12, .5), _bits(100, .3), _bits(10000, .5), _bits(10000, .9), "10000\n" + "0" * 10000, "9999\n" + "10" * 4999 + "1"])],
 ex=[("5\n01100", "2번 스위치를 누르면 00011이 되고, 4번 스위치를 누르면 모두 꺼져요."), ("4\n1011", "1번, 2번, 3번 스위치를 차례로 눌러요.")],
 hint="1번 전등을 바꿀 수 있는 스위치는 1번뿐이에요. 1번 전등부터 차례로 정해 보세요.", sol="왼쪽부터 보면, i번 전등은 i번보다 오른쪽 스위치로는 바꿀 수 없어요. 그래서 i번 차례에 아직 켜져 있으면 <b>반드시</b> i번을 눌러야 해요.|스위치를 정말로 누르며 오른쪽을 모두 바꾸면 N이 클 때 오래 걸려요. 지금까지 누른 횟수가 홀수이면 전등이 뒤집혀 있다는 것만 기억하면 돼요. 지금 상태를 `flip`에 두고, 전등의 글자와 `flip`이 다르면 켜져 있는 거예요.|한 번 훑으면 끝나요.",
 cpp="""int n, ans = 0;
string s;
cin >> n >> s;
char flip = '0';
for (int i = 0; i < n; i++) {
    if (s[i] != flip) {
        ans++;
        flip = s[i];
    }
}
cout << ans << endl;""",
 py="""n = int(input())
s = input()
flip = "0"
ans = 0
for x in s:
    if x != flip:
        ans += 1
        flip = x
print(ans)""")
def _b(s):
    n, k, *a = ints(s); best = {0: 0}
    for m in range(1, 1 << n):
        best[m] = min(best[m & ~t] + 2 * max(a[i] for i in range(n) if t >> i & 1) for t in range(1, m + 1) if t & m == t and bin(t).count("1") <= k)
    return best[(1 << n) - 1]
def _f(s): n, k, *a = ints(s); return 2 * sum(sorted(a, reverse=True)[::k])
_fl = lambda n, k, m: f"{n} {k}\n{J(arr(n, 1, m))}"
prob((1, 2), n="꽃밭에 물 주기", t="그리디와 정렬", f=_f, b=_b, g=lambda: _fl(ri(1, 6), ri(1, 4), 9),
 v=lambda s: (lambda n, k, *a: (1 <= n <= 10000 and 1 <= k <= 10000 and len(a) == n and 1 <= min(a) <= max(a) <= 10000, k == 1, n <= k, True))(*ints(s)),
 q="<p>곧은 길의 맨 왼쪽에 수도가 있고, 길을 따라 화분 N개가 놓여 있어요. 물뿌리개를 한 번 가득 채우면 화분 <b>K개까지</b> 물을 줄 수 있어요.</p><p>수도에서 물을 채워 출발하고, 물이 떨어지면 수도로 돌아와 다시 채워요. 모든 화분에 물을 준 다음에는 <b>수도로 돌아와야</b> 해요. 어느 화분부터 물을 줄지는 마음대로 정해요.</p><p>걸어야 하는 거리의 최솟값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 화분의 수 N과 한 번에 물을 줄 수 있는 화분의 수 K가 공백으로 나뉘어 주어져요.", "둘째 줄에 수도에서 화분까지의 거리 N개가 공백으로 나뉘어 주어져요. 거리의 차례는 정해져 있지 않아요."], o="걸어야 하는 거리의 최솟값을 출력해요.", lim=["1 ≤ N, K ≤ 10000", "1 ≤ 거리 ≤ 10000", "주어지는 수는 모두 정수예요. 거리가 같은 화분이 있을 수 있어요."],
 sub=[(15, "K = 1", lambda: [_fl(1, 1, 50), _fl(5, 1, 20), _fl(1000, 1, 10000), _fl(10000, 1, 10000)]), (25, "N ≤ K", lambda: [_fl(3, 3, 30), _fl(4, 9, 100), _fl(1000, 10000, 9000)]), (60, "추가 조건이 없어요.", lambda: [_fl(7, 3, 20), _fl(50, 7, 1000), _fl(10000, 2, 10000), _fl(10000, 333, 10000), _fl(9999, 10, 30), "4 3\n1 9 9 9"])],
 ex=[("5 2\n3 8 1 6 4", "8과 6, 4와 3, 1로 나누어 다녀와요. 16 + 8 + 2 = 26이에요."), ("3 5\n2 7 4", "한 번에 모두 줄 수 있어요. 가장 먼 7까지 다녀와요.")],
 hint="한 번 나갔다 올 때 걷는 거리는 그때 간 화분 가운데 가장 먼 화분만으로 정해져요.", sol="가장 먼 화분에는 어차피 한 번 가야 해요. 그때 <b>그다음으로 먼 화분들</b>을 함께 해결하면 남은 화분이 가장 가까워져요.|거리를 큰 수부터 정렬하고 K개씩 묶어요. 묶음마다 맨 앞의 거리 × 2를 더해요.|가까운 화분부터 K개씩 묶으면 마지막 묶음에 먼 화분이 조금만 남아 손해예요. 첫 번째 예제에서 직접 견주어 보세요.",
 cpp="""int n, k;
cin >> n >> k;
vector<int> a(n);
for (int i = 0; i < n; i++) cin >> a[i];
sort(a.begin(), a.end());
int ans = 0;
for (int i = n - 1; i >= 0; i -= k) ans += a[i] * 2;
cout << ans << endl;""",
 py="""n, k = map(int, input().split())
a = list(map(int, input().split()))
a.sort(reverse=True)
ans = 0
for i in range(0, n, k):
    ans += a[i] * 2
print(ans)""")
def _f(s):
    n, m, g = grid(s); (a,), (k,), (e,) = at(g, "S"), at(g, "K"), at(g, "E"); x = bfs(g, [a], lambda c: c not in "#D").get(k); y = bfs(g, [k], lambda c: c != "#").get(e); return -1 if x is None or y is None else x + y
def _b(s):
    n, m, g = grid(s); q = [(*at(g, "S")[0], 0)]; d = {q[0]: 0}
    for r, c, k in q:
        if g[r][c] == "E" and k: return d[r, c, k]
        for a, b in D4:
            y, x = r + a, c + b
            if 0 <= y < n and 0 <= x < m and g[y][x] != "#" and (k or g[y][x] != "D"):
                p = y, x, int(k or g[y][x] == "K")
                if p not in d: d[p] = d[r, c, k] + 1; q.append(p)
    return -1
def _long():
    g = snake(99, 100, "S", "K"); g[50][40] = "E"; g[51][40] = "D"; g[49][40] = "D"; return G(g)
prob((1, 3), n="열쇠와 문", t="너비 우선 탐색", f=_f, b=_b, g=lambda: put(ri(1, 4), ri(3, 5), ".#D", "SKE", (5, 2, 2)),
 v=lambda s: (lambda n, m, g: (1 <= n <= 100 and 1 <= m <= 100 and len(g) == n and all(len(r) == m for r in g) and all("".join(g).count(c) == 1 for c in "SKE") and set("".join(g)) <= set("SKE.#D"), n == 1, not set("".join(g)) & set("#D"), "D" not in "".join(g), True))(*grid(s)),
 q="<p>로봇이 세로 N칸, 가로 M칸인 건물에 있어요. 로봇은 한 번에 위, 아래, 왼쪽, 오른쪽으로 한 칸씩 움직여요. 로봇은 <b>열쇠를 주워서 출구로</b> 가야 해요.</p><ul><li><code>S</code>는 로봇이 처음 있는 칸, <code>K</code>는 열쇠, <code>E</code>는 출구이고 하나씩만 있어요.</li><li><code>.</code>은 빈칸이고, <code>#</code>은 벽이라 지나갈 수 없어요.</li><li><code>D</code>는 문이에요. <b>열쇠를 주운 다음에만</b> 지나갈 수 있어요. 열쇠 하나로 모든 문을 몇 번이든 지나갈 수 있어요.</li></ul><p>열쇠가 있는 칸에 가면 저절로 열쇠를 주워요. 열쇠를 줍기 전에 출구 칸을 지나가도 돼요. 열쇠를 가지고 출구에 갈 때까지 움직이는 횟수의 최솟값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 N과 M이 공백으로 나뉘어 주어져요.", "다음 N줄에 건물의 모습이 M글자씩 공백 없이 주어져요."], o="움직이는 횟수의 최솟값을 출력해요. 열쇠를 가지고 출구에 갈 수 없으면 -1을 출력해요.", lim=["1 ≤ N, M ≤ 100"],
 sub=[(15, "N = 1", lambda: ["1 3\nSKE", "1 5\nKS.DE", "1 7\nK.D.S.E", "1 6\nE.S..K", "1 5\nK#S.E", "1 100\nS" + "." * 40 + "K" + "D" * 57 + "E"]), (25, "벽과 문이 없어요.", lambda: [put(n, m, ".", "SKE") for n, m in ((2, 3), (7, 5), (100, 100), (90, 100))]), (25, "문이 없어요.", lambda: [put(n, m, ".#", "SKE", (3, 1)) for n, m in ((5, 5), (30, 40), (100, 100), (100, 100))] + [G(snake(99, 100, "S", "K")[:-1] + [["."] * 99 + ["E"]]).replace(".", "K", 1), "3 3\nS#E\n.#.\nK#."]), (35, "추가 조건이 없어요.", lambda: [put(n, m, ".#D", "SKE", (6, 2, 2)) for n, m in ((5, 6), (30, 30), (100, 100), (100, 97))] + [_long(), "3 5\nSDKDE\n.###.\n.....", "2 4\nSD.K\n##.E"])],
 ex=[("4 5\nS.#E.\n..#D#\n.....\nK.#..", "S에서 K까지 3번, K에서 문을 지나 E까지 6번 움직여요."), ("2 4\nSDKE\n.#..", "열쇠가 문 뒤에 있어서 주울 수 없어요.")],
 hint="가는 길을 둘로 나누어 보세요. S에서 K까지, 그리고 K에서 E까지예요.", sol="반드시 열쇠를 거쳐야 하니 (S에서 K까지 가장 짧은 길) + (K에서 E까지 가장 짧은 길)이 답이에요.|칸마다 이동하는 값이 1이니 가장 짧은 길은 너비 우선 탐색(BFS)으로 구해요. 첫 번째 탐색에서는 문을 <b>벽처럼</b> 막고, 두 번째 탐색에서는 문을 빈칸처럼 지나가요.|같은 탐색을 두 번 하니 함수로 만들면 편해요. 둘 중 하나라도 갈 수 없으면 −1이에요.",
 top="""int n, m;
string g[100];

int bfs(char from, char to, bool key) {
    vector<vector<int> > d(n, vector<int>(m, -1));
    queue<pair<int, int> > q;
    for (int i = 0; i < n; i++)
        for (int j = 0; j < m; j++)
            if (g[i][j] == from) {
                d[i][j] = 0;
                q.push(make_pair(i, j));
            }
    int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    while (!q.empty()) {
        int r = q.front().first, c = q.front().second;
        q.pop();
        if (g[r][c] == to) return d[r][c];
        for (int k = 0; k < 4; k++) {
            int nr = r + dr[k], nc = c + dc[k];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
            if (g[nr][nc] == '#' || d[nr][nc] != -1) continue;
            if (g[nr][nc] == 'D' && !key) continue;
            d[nr][nc] = d[r][c] + 1;
            q.push(make_pair(nr, nc));
        }
    }
    return -1;
}
""",
 cpp="""cin >> n >> m;
for (int i = 0; i < n; i++) cin >> g[i];
int a = bfs('S', 'K', false), b = bfs('K', 'E', true);
if (a == -1 || b == -1) cout << -1 << endl;
else cout << a + b << endl;""",
 py="""from collections import deque

n, m = map(int, input().split())
g = [input() for _ in range(n)]

def bfs(start, goal, block):
    d = [[-1] * m for _ in range(n)]
    q = deque()
    for i in range(n):
        for j in range(m):
            if g[i][j] == start:
                d[i][j] = 0
                q.append((i, j))
    while q:
        r, c = q.popleft()
        if g[r][c] == goal:
            return d[r][c]
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < n and 0 <= nc < m and d[nr][nc] == -1 and g[nr][nc] not in block:
                d[nr][nc] = d[r][c] + 1
                q.append((nr, nc))
    return -1

a = bfs("S", "K", "#D")
b = bfs("K", "E", "#")
print(-1 if a == -1 or b == -1 else a + b)""")
def _f(s):      # 쿠폰을 쓸 책을 하나 정하고, 앞과 뒤의 책으로 따로 만든 표를 이어 붙인다
    n, k, *a = ints(s); I = list(zip(a[::2], a[1::2])); add = lambda d, p, v: [max(x, d[c - p] + v) if c >= p else x for c, x in enumerate(d)]; pre = [[0] * (k + 1)]; suf = [[0] * (k + 1)]
    for p, v in I: pre.append(add(pre[-1], p, v))
    for p, v in reversed(I): suf.append(add(suf[-1], p, v))
    best = pre[n][k]
    for i, (p, v) in enumerate(I):
        if p // 2 <= k: x, y = pre[i], suf[n - 1 - i]; w = k - p // 2; best = max(best, v + max(map(int.__add__, x[:w + 1], y[w::-1])))
    return best
def _b(s):
    n, k, *a = ints(s); best = 0
    for t in itertools.product((0, 1, 2), repeat=n):
        if t.count(2) <= 1 and sum(a[2 * i] // (1, 1, 2)[x] for i, x in enumerate(t) if x) <= k: best = max(best, sum(a[2 * i + 1] for i, x in enumerate(t) if x))
    return best
_bk = lambda n, k, lo, hi, v=1000: f"{n} {k}\n" + rows((2 * ri(lo, hi), ri(1, v)) for _ in range(n))
prob((1, 4), n="반값 쿠폰 한 장", t="동적 계획법", f=_f, b=_b, g=lambda: _bk(ri(1, 6), ri(1, 25), 1, 8, 20),
 v=lambda s: (lambda n, k, *a: (1 <= n <= 100 and 1 <= k <= 1000 and len(a) == 2 * n and all(p % 2 == 0 and 2 <= p <= 10000 for p in a[::2]) and all(1 <= x <= 1000 for x in a[1::2]), n == 1, all(p > k for p in a[::2]), n <= 10, True))(*ints(s)),
 q="<p>책방에 책이 N권 있어요. 책마다 가격과 재미 점수가 있고, 같은 책은 한 번만 살 수 있어요. 나는 K원과 <b>반값 쿠폰 한 장</b>을 가지고 있어요.</p><p>쿠폰을 쓰면 책 <b>한 권</b>을 반값에 살 수 있어요. 쿠폰은 쓰지 않아도 돼요. 산 책들의 재미 점수를 모두 더한 값의 최댓값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 책의 수 N과 가진 돈 K가 공백으로 나뉘어 주어져요.", "다음 N줄에 책 한 권의 가격과 재미 점수가 공백으로 나뉘어 주어져요."], o="재미 점수의 합의 최댓값을 출력해요. 한 권도 살 수 없으면 0을 출력해요.", lim=["1 ≤ N ≤ 100", "1 ≤ K ≤ 1000", "2 ≤ 책의 가격 ≤ 10000", "1 ≤ 재미 점수 ≤ 1000", "주어지는 수는 모두 정수이고, 책의 가격은 모두 짝수예요."],
 sub=[(10, "N = 1", lambda: ["1 10\n20 7", "1 10\n22 7", "1 10\n10 1000", "1 1000\n2000 3"]), (20, "모든 책의 가격이 K보다 커요.", lambda: [_bk(5, 30, 16, 50), _bk(100, 1000, 501, 1200), _bk(100, 900, 451, 1500), "2 1\n4 5\n6 9"]), (25, "N ≤ 10", lambda: [_bk(4, 40, 3, 20), _bk(9, 200, 10, 70), _bk(10, 1000, 50, 300), _bk(10, 1000, 50, 600)]), (45, "추가 조건이 없어요.", lambda: [_bk(100, 1000, 1, 100), _bk(100, 1000, 40, 600), _bk(100, 999, 5, 40), _bk(60, 300, 1, 100), "3 100\n100 60\n60 40\n80 45"])],
 ex=[("3 10\n8 7\n6 5\n12 9", "12원짜리 책을 쿠폰으로 6원에 사면 4원이 남아 더 살 수 없어요. 8원짜리를 4원에 사고 6원짜리를 그대로 사면 10원으로 12점이에요."), ("2 3\n8 5\n10 6", "쿠폰을 써도 4원과 5원이라 한 권도 살 수 없어요.")],
 hint="쿠폰이 없는 문제를 먼저 풀어 보세요. 그다음 표를 하나 더 만들어 '쿠폰을 벌써 쓴 때'를 적어요.", sol="`a[c]`를 쿠폰을 쓰지 않고 c원 안에서 얻는 가장 큰 점수, `b[c]`를 쿠폰을 벌써 썼을 때의 가장 큰 점수라고 해요.|책 한 권(가격 p, 점수 v)을 볼 때마다 표를 고쳐요. `b[c]`는 쿠폰을 이미 쓴 뒤 제값에 사는 `b[c - p] + v`와, 지금 쿠폰을 쓰는 `a[c - p/2] + v` 가운데 큰 값이에요. `a[c]`는 `a[c - p] + v`와 견줘요.|같은 책을 두 번 사지 않으려면 <b>큰 돈부터 작은 돈으로</b> 가며 고치고, `b[c]`를 `a[c]`보다 먼저 고쳐요. 파이썬 코드처럼 새 표를 따로 만들면 가는 방향은 상관없어요. 점수가 가장 큰 책이나 가장 비싼 책에 쿠폰을 쓰는 방법은 틀려요.",
 cpp="""int n, k;
cin >> n >> k;
vector<int> a(k + 1, 0), b(k + 1, 0);
for (int i = 0; i < n; i++) {
    int p, v;
    cin >> p >> v;
    for (int c = k; c >= 0; c--) {
        if (c >= p) b[c] = max(b[c], b[c - p] + v);
        if (c >= p / 2) b[c] = max(b[c], a[c - p / 2] + v);
        if (c >= p) a[c] = max(a[c], a[c - p] + v);
    }
}
cout << max(a[k], b[k]) << endl;""",
 py="""n, k = map(int, input().split())
a = [0] * (k + 1)
b = [0] * (k + 1)
for _ in range(n):
    p, v = map(int, input().split())
    h = p // 2
    b = [max(b[c], b[c - p] + v if c >= p else 0, a[c - h] + v if c >= h else 0) for c in range(k + 1)]
    a = [max(a[c], a[c - p] + v if c >= p else 0) for c in range(k + 1)]
print(max(a[k], b[k]))""")

# ---- 2회
def _f(s): n, *a = ints(s); d = [abs(x - y) for x, y in zip(a[:n // 2], a[::-1])]; return sum(d) - max(d)
def _b(s):
    n, *a = ints(s); best = 10 ** 9
    for h in itertools.product(range(max(a) + 1), repeat=(n + 1) // 2):
        t = list(h) + list(h[:n // 2])[::-1]; d = [abs(x - y) for x, y in zip(a, t)]; best = min(best, sum(d) - max(d))
    return best
_ar = lambda n, a, b: f"{n}\n{J(arr(n, a, b))}"
prob((2, 1), n="숫자 띠 접기", t="배열과 최댓값", f=_f, b=_b, g=lambda: _ar(ri(2, 6), 0, 4),
 v=lambda s: (lambda n, *a: (2 <= n <= 1000 and len(a) == n and 0 <= min(a) <= max(a) <= 1000, n == 4, max(a) <= 1, True))(*ints(s)),
 q="<p>숫자 N개가 한 줄로 적힌 종이띠가 있어요. 띠를 가운데에서 반으로 접으면 첫 번째 수와 마지막 수, 두 번째 수와 끝에서 두 번째 수가 차례로 만나요. N이 홀수이면 한가운데 수는 아무와도 만나지 않아요.</p><p>만나는 두 수를 <b>모두 같게</b> 만들려고 해요. 수 하나를 1 늘리거나 1 줄이는 데 <b>1초</b>가 걸려요. 그리고 <b>마법 지우개</b>를 한 번 쓸 수 있어요. 마법 지우개는 수 하나를 시간을 들이지 않고 원하는 수로 바꿔요.</p><p>걸리는 시간의 최솟값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 수의 개수 N이 주어져요.", "둘째 줄에 띠에 적힌 수 N개가 왼쪽부터 공백으로 나뉘어 주어져요."], o="걸리는 시간의 최솟값을 초 단위로 출력해요.", lim=["2 ≤ N ≤ 1000", "0 ≤ 적힌 수 ≤ 1000", "주어지는 수는 모두 정수예요."],
 sub=[(20, "N = 4", lambda: ["4\n1 5 7 3", "4\n0 0 0 0", "4\n10 3 3 1", "4\n1000 0 1000 0", "4\n9 2 6 9"]), (30, "적힌 수는 모두 0 또는 1이에요.", lambda: [_ar(n, 0, 1) for n in (2, 7, 30, 999, 1000)] + ["6\n0 1 1 1 1 0"]), (50, "추가 조건이 없어요.", lambda: [_ar(n, 0, m) for n, m in ((2, 1000), (3, 1000), (9, 20), (101, 1000), (1000, 1000), (999, 1000))])],
 ex=[("5\n3 8 1 2 4", "3과 4의 차이는 1, 8과 2의 차이는 6이에요. 8에 마법 지우개를 쓰면 1초만 걸려요."), ("4\n7 5 5 7", "벌써 모두 같아요.")],
 hint="만나는 두 수를 같게 만드는 데 걸리는 시간은 두 수의 차이와 같아요.", sol="i번째 수와 끝에서 i번째 수의 차이를 모두 더하면 지우개 없이 걸리는 시간이에요.|마법 지우개는 한 짝을 공짜로 해결해 줘요. 그러니 <b>차이가 가장 큰 짝</b>에 쓰는 것이 가장 좋아요. 답은 (차이의 합) − (차이의 최댓값)이에요.",
 cpp="""int n, a[1000];
cin >> n;
for (int i = 0; i < n; i++) cin >> a[i];
int sum = 0, big = 0;
for (int i = 0; i < n / 2; i++) {
    int d = abs(a[i] - a[n - 1 - i]);
    sum += d;
    if (d > big) big = d;
}
cout << sum - big << endl;""",
 py="""n = int(input())
a = list(map(int, input().split()))
total = 0
big = 0
for i in range(n // 2):
    d = abs(a[i] - a[n - 1 - i])
    total += d
    big = max(big, d)
print(total - big)""")
def _f(s):      # 작은 사람부터, 남은 가장 작은 사람과 짝짓는다
    n, m, d, *a = ints(s); x, y = sorted(a[:n]), sorted(a[n:]); j = c = 0
    for h in x:
        while j < m and y[j] < h - d: j += 1
        if j < m and y[j] <= h + d: j += 1; c += 1
    return c
def _b(s):
    n, m, d, *a = ints(s); x, y = a[:n], a[n:]
    go = lambda i, u: 0 if i == n else max([go(i + 1, u)] + [1 + go(i + 1, u | 1 << j) for j in range(m) if not u >> j & 1 and abs(x[i] - y[j]) <= d])
    return go(0, 0)
_pr = lambda n, m, d, a, b: f"{n} {m} {d}\n{J(arr(n, a, b))}\n{J(arr(m, a, b))}"
prob((2, 2), n="춤 짝꿍 정하기", t="정렬과 투 포인터", f=_f, b=_b, g=lambda: _pr(ri(1, 5), ri(1, 5), ri(0, 3), 1, 12),
 v=lambda s: (lambda n, m, d, *a: (1 <= n <= 10000 and 1 <= m <= 10000 and 0 <= d <= 100000 and len(a) == n + m and 1 <= min(a) <= max(a) <= 100000, n == 1, d == 0, n <= 200 and m <= 200, True))(*ints(s)),
 q="<p>빨간 모둠 N명과 파란 모둠 M명이 함께 춤을 춰요. 빨간 모둠에서 한 명, 파란 모둠에서 한 명을 골라 짝을 지어요. 한 사람은 한 번만 짝이 될 수 있어요.</p><p>두 사람의 키 차이가 <b>D 이하</b>일 때만 짝이 될 수 있어요. 만들 수 있는 짝의 수의 최댓값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 N, M, D가 공백으로 나뉘어 주어져요.", "둘째 줄에 빨간 모둠의 키 N개가 공백으로 나뉘어 주어져요.", "셋째 줄에 파란 모둠의 키 M개가 공백으로 나뉘어 주어져요."], o="짝의 수의 최댓값을 출력해요.", lim=["1 ≤ N, M ≤ 10000", "0 ≤ D ≤ 100000", "1 ≤ 키 ≤ 100000", "주어지는 수는 모두 정수예요."],
 sub=[(10, "N = 1", lambda: [_pr(1, 1, 5, 1, 12), "1 3 2\n10\n1 13 20", "1 4 2\n10\n30 1 12 50", _pr(1, 10000, 0, 1, 9000)]), (20, "D = 0", lambda: [_pr(5, 6, 0, 1, 5), _pr(200, 100, 0, 1, 150), _pr(10000, 10000, 0, 1, 9000)]), (30, "N, M ≤ 200", lambda: [_pr(6, 6, 3, 1, 30), _pr(200, 200, 2, 1, 900), _pr(150, 200, 40, 1, 9000), "3 3 2\n3 5 7\n1 3 5"]), (40, "추가 조건이 없어요.", lambda: [_pr(10000, 10000, 4, 1, 90000), _pr(10000, 9000, 1, 1, 50000), _pr(9000, 10000, 100000, 1, 100000)])],
 ex=[("4 3 2\n10 14 11 20\n12 9 17", "10과 9, 11과 12가 짝이 돼요. 14와 12도 가능하지만 세 짝을 만들 수는 없어요."), ("2 2 0\n5 5\n5 6", "키가 똑같아야 해요. 5와 5 한 짝만 돼요.")],
 hint="두 모둠을 키 순서로 세우고, 가장 작은 두 사람부터 견주어 보세요.", sol="두 모둠을 작은 키부터 정렬하고, 각 모둠의 맨 앞사람을 견줘요.|키 차이가 D 이하이면 짝을 지어요. 차이가 D보다 크면 <b>더 작은 사람</b>은 상대 모둠의 누구와도 짝이 될 수 없어요. 뒤에는 더 큰 사람만 있으니까요. 그 사람을 빼고 다음 사람을 봐요.|두 손가락으로 두 줄을 한 번씩만 훑으니 빨라요. 정렬하지 않고 앞에서부터 아무나 짝지으면 나중 사람의 짝을 빼앗을 수 있어요.",
 cpp="""int n, m, d;
cin >> n >> m >> d;
vector<int> a(n), b(m);
for (int i = 0; i < n; i++) cin >> a[i];
for (int i = 0; i < m; i++) cin >> b[i];
sort(a.begin(), a.end());
sort(b.begin(), b.end());
int i = 0, j = 0, ans = 0;
while (i < n && j < m) {
    if (abs(a[i] - b[j]) <= d) {
        ans++;
        i++;
        j++;
    }
    else if (a[i] < b[j]) i++;
    else j++;
}
cout << ans << endl;""",
 py="""n, m, d = map(int, input().split())
a = sorted(map(int, input().split()))
b = sorted(map(int, input().split()))
i = j = ans = 0
while i < n and j < m:
    if abs(a[i] - b[j]) <= d:
        ans += 1
        i += 1
        j += 1
    elif a[i] < b[j]:
        i += 1
    else:
        j += 1
print(ans)""")
def _rum(s): n, m, *a = ints(s); return n, a[:n], [(a[i], a[i + 1]) for i in range(n, n + 2 * m, 2)]
def _f(s):
    n, c, e = _rum(s); F = [[] for _ in range(n)]; left = c[:]; now = [0]; seen = {0}; day = 0
    for x, y in e: F[x - 1].append(y - 1); F[y - 1].append(x - 1)
    while 1:
        new = []
        for x in now:
            for y in F[x]:
                if y not in seen:
                    left[y] -= 1
                    if left[y] == 0: seen.add(y); new.append(y)
        if not new: return f"{len(seen)} {day}"
        now = new; day += 1
def _b(s):
    n, c, e = _rum(s); know = {1}; day = 0
    while 1:
        new = {i for i in range(1, n + 1) if i not in know and sum((x == i and y in know) or (y == i and x in know) for x, y in e) >= c[i - 1]}
        if not new: return f"{len(know)} {day}"
        know |= new; day += 1
def _ed(n, m, tree=True):
    s = set()
    if tree: s = {(ri(max(1, i - 6), i - 1), i) for i in range(2, n + 1)}
    while len(s) < min(m, n * (n - 1) // 2): x, y = sorted(R.sample(range(1, n + 1), 2)); s.add((x, y))
    s = [p if R.random() < .5 else p[::-1] for p in sorted(s)]; R.shuffle(s); return s
_rm = lambda n, e, c: f"{n} {len(e)}\n{J([0] + c)}\n{rows(e)}"
def _rs(n, m, k):      # 앞 번호 친구만으로도 되도록 하면 끝까지 퍼진다. 몇 명만 어렵게
    e = _ed(n, m); lo = [0] * (n + 1)
    for x, y in e: lo[max(x, y)] += 1
    return _rm(n, e, [ri(1, max(1, min(k, lo[i]))) + (R.random() < .01) for i in range(2, n + 1)])
prob((2, 3), n="소문이 퍼지는 날", t="큐와 너비 우선 탐색", f=_f, b=_b, g=lambda: (lambda n: _rm(n, _ed(n, ri(1, 9), False), arr(n - 1, 1, 3)))(ri(2, 6)),
 v=lambda s: (lambda n, c, e: (2 <= n <= 2000 and 1 <= len(e) <= 10000 and c[0] == 0 and all(1 <= x <= 2000 for x in c[1:]) and len({tuple(sorted(p)) for p in e}) == len(e) and all(1 <= x <= n and 1 <= y <= n and x != y for x, y in e), n <= 3, set(c[1:]) == {1}, sorted(tuple(sorted(p)) for p in e) == [(i, i + 1) for i in range(1, n)], True))(*_rum(s)),
 q="<p>학생 N명이 있고, 서로 친구인 두 사람이 M쌍 있어요. 처음에는 <b>1번 학생만</b> 소문을 알아요.</p><p>소문을 모르는 i번 학생은 <b>친구 가운데 C<sub>i</sub>명 이상</b>이 소문을 알고 있으면, 바로 <b>다음 날</b> 소문을 알게 돼요. 처음을 0일이라고 해요. 예를 들어 C<sub>i</sub>명이 0일에 이미 알고 있었다면 i번은 1일에 알게 돼요.</p><p>더 이상 새로 알게 되는 학생이 없을 때, 소문을 아는 학생의 수와 마지막으로 새로 알게 된 학생이 나온 날을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 학생의 수 N과 친구 쌍의 수 M이 공백으로 나뉘어 주어져요.", "둘째 줄에 C₁부터 Cₙ까지 N개의 수가 공백으로 나뉘어 주어져요. C₁은 언제나 0이에요.", "다음 M줄에 서로 친구인 두 학생의 번호가 공백으로 나뉘어 주어져요. 같은 쌍은 한 번만 나와요."], o="소문을 아는 학생의 수와 마지막 날을 공백으로 나누어 한 줄에 출력해요. 새로 알게 된 학생이 한 명도 없으면 날은 0이에요.", lim=["2 ≤ N ≤ 2000", "1 ≤ M ≤ 10000", "2번부터 N번까지의 C는 1 이상 2000 이하인 정수예요."],
 sub=[(10, "N ≤ 3", lambda: ["2 1\n0 1\n2 1", "2 1\n0 2\n1 2", "3 3\n0 1 2\n1 2\n2 3\n1 3", "3 2\n0 1 1\n1 2\n3 2", "3 1\n0 1 1\n2 3"]), (25, "2번부터 N번까지의 C가 모두 1이에요.", lambda: [_rm(n, _ed(n, m, t), [1] * (n - 1)) for n, m, t in ((6, 7, 1), (100, 80, 0), (2000, 3000, 1), (2000, 2200, 0))]), (20, "M = N − 1이고, 번호가 1만큼 차이 나는 두 학생만 모두 친구예요.", lambda: [_rm(n, R.sample([(i, i + 1) for i in range(1, n)], n - 1), c) for n, c in ((5, [1] * 4), (7, [1, 1, 2, 1, 1, 1]), (2000, [1] * 1999), (2000, [1] * 1500 + arr(499, 1, 2)))]), (45, "추가 조건이 없어요.", lambda: [_rs(8, 14, 2), _rs(300, 900, 2), _rs(2000, 6000, 3), _rs(2000, 10000, 2), _rs(2000, 10000, 5)])],
 ex=[("5 5\n0 1 2 1 2\n1 2\n1 3\n2 3\n3 4\n4 5", "1일에 2번, 2일에 3번(친구 1, 2번이 알아요), 3일에 4번이 알게 돼요. 5번은 친구가 한 명뿐이라 두 명이 될 수 없어요."), ("3 1\n0 1 1\n2 3", "1번에게는 친구가 없어요.")],
 hint="날마다 모든 학생을 다시 볼 필요는 없어요. 누가 새로 알게 되면 그 친구들만 살펴보면 돼요.", sol="학생마다 '소문을 아는 친구의 수' `cnt`를 적어 둬요.|소문을 새로 안 학생을 큐에 넣어요. 큐에서 한 명을 꺼낼 때마다 그 친구들의 `cnt`를 1 늘리고, `cnt`가 <b>딱 C가 되는 순간</b> 그 친구의 날을 (꺼낸 학생의 날 + 1)로 정하고 큐에 넣어요.|큐에는 날이 빠른 학생부터 들어 있으니, C번째로 꺼낸 친구가 가장 늦게 안 친구예요. 그래서 날이 맞아요. 1번 학생은 C가 0이라 다시 큐에 들어가지 않아요.",
 cpp="""int n, m;
cin >> n >> m;
vector<int> need(n + 1), cnt(n + 1, 0), day(n + 1, 0);
vector<vector<int> > f(n + 1);
for (int i = 1; i <= n; i++) cin >> need[i];
for (int i = 0; i < m; i++) {
    int x, y;
    cin >> x >> y;
    f[x].push_back(y);
    f[y].push_back(x);
}
queue<int> q;
q.push(1);
int people = 0, last = 0;
while (!q.empty()) {
    int x = q.front();
    q.pop();
    people++;
    last = day[x];
    for (int i = 0; i < (int)f[x].size(); i++) {
        int y = f[x][i];
        cnt[y]++;
        if (cnt[y] == need[y]) {
            day[y] = day[x] + 1;
            q.push(y);
        }
    }
}
cout << people << " " << last << endl;""",
 py="""from collections import deque

n, m = map(int, input().split())
need = [0] + list(map(int, input().split()))
f = [[] for _ in range(n + 1)]
for _ in range(m):
    x, y = map(int, input().split())
    f[x].append(y)
    f[y].append(x)
cnt = [0] * (n + 1)
day = [0] * (n + 1)
q = deque([1])
people = last = 0
while q:
    x = q.popleft()
    people += 1
    last = day[x]
    for y in f[x]:
        cnt[y] += 1
        if cnt[y] == need[y]:
            day[y] = day[x] + 1
            q.append(y)
print(people, last)""")
_tri = lambda a: list(zip(a[::3], a[1::3], a[2::3]))
def _f(s):      # 끝나는 시각으로 정렬하고 이분 탐색
    n, r, *a = ints(s); T = sorted((e, b, p) for b, e, p in _tri(a)); E = [t[0] for t in T]; d = [0]
    for e, b, p in T: d.append(max(d[-1], d[bisect_right(E, b - r)] + p))
    return d[-1]
def _b(s):
    n, r, *a = ints(s); T = sorted(_tri(a)); best = 0
    for m in range(1 << n):
        t = [T[i] for i in range(n) if m >> i & 1]
        if all(x[1] + r <= y[0] for x, y in zip(t, t[1:])): best = max(best, sum(x[2] for x in t))
    return best
def _sh(n, r, M, w, p=1000, same=0):
    o = []
    for _ in range(n): b = ri(0, M - 1); o.append((b, min(M, b + ri(1, w)), same or ri(1, p)))
    return f"{n} {r}\n{rows(o)}"
prob((2, 4), n="공연장 빌려주기", t="동적 계획법과 정렬", f=_f, b=_b, g=lambda: _sh(ri(1, 8), ri(0, 3), 20, 7, 20),
 v=lambda s: (lambda n, r, *a: (1 <= n <= 5000 and 0 <= r <= 1000 and len(a) == 3 * n and all(0 <= b < e <= 50000 and 1 <= p <= 1000 for b, e, p in _tri(a)), n <= 2, n <= 15, len(set(a[2::3])) == 1, True))(*ints(s)),
 q="<p>공연장이 하나 있어요. 공연장을 빌리고 싶다는 신청이 N개 들어왔어요. 신청마다 시작 시각 S, 끝 시각 E, 내는 돈 P가 적혀 있어요. 신청은 받아들이거나 거절할 수 있어요.</p><p>공연이 하나 끝나면 <b>R분 동안 청소</b>를 해야 다음 공연을 시작할 수 있어요. 즉, 앞 공연의 끝 시각이 E이면 다음 공연의 시작 시각은 <b>E + R 이상</b>이어야 해요.</p><p>받을 수 있는 돈의 합의 최댓값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 신청의 수 N과 청소 시간 R이 공백으로 나뉘어 주어져요.", "다음 N줄에 신청 하나의 S, E, P가 공백으로 나뉘어 주어져요."], o="받을 수 있는 돈의 합의 최댓값을 출력해요.", lim=["1 ≤ N ≤ 5000", "0 ≤ R ≤ 1000", "0 ≤ S < E ≤ 50000", "1 ≤ P ≤ 1000", "주어지는 수는 모두 정수예요."],
 sub=[(10, "N ≤ 2", lambda: ["1 5\n0 3 9", "2 2\n0 3 5\n5 9 6", "2 3\n0 3 5\n5 9 6", "2 0\n5 9 7\n1 5 4"]), (20, "N ≤ 15", lambda: [_sh(6, 3, 40, 12), _sh(15, 0, 100, 25), _sh(15, 1000, 50000, 15000), _sh(14, 10, 300, 60)]), (25, "모든 신청의 P가 같아요.", lambda: [_sh(20, 2, 100, 20, same=7), _sh(2000, 5, 50000, 900, same=1000), _sh(5000, 0, 50000, 100, same=1), _sh(1000, 1000, 45000, 9000, same=30)]), (45, "추가 조건이 없어요.", lambda: [_sh(200, 20, 3000, 300), _sh(5000, 30, 50000, 400), _sh(5000, 0, 50000, 30000), _sh(5000, 1000, 50000, 3000), "3 1\n0 10 9\n1 4 5\n5 9 5"])],
 ex=[("4 2\n0 5 10\n6 9 8\n7 12 9\n11 15 7", "0~5와 7~12를 받으면 19예요. 0~5 다음에 6~9는 청소 시간이 모자라요. 6~9와 11~15는 15예요."), ("3 0\n0 9 10\n0 4 6\n4 9 6", "청소가 없으면 끝나자마자 시작할 수 있어요.")],
 hint="t분까지 끝난 공연만으로 얻는 가장 큰 돈을 시각마다 차례로 적어 보세요.", sol="`d[t]`를 t분까지 끝난 공연들로 받을 수 있는 가장 큰 돈이라고 해요.|t분에 끝나는 공연이 없으면 `d[t] = d[t - 1]`이에요. t분에 끝나는 공연(S, P)이 있으면, 그 앞의 공연은 S − R분까지 끝나야 하니 `d[S - R] + P`와 견주어 큰 값을 적어요. S − R이 0보다 작으면 앞에 아무 공연도 없는 것이니 0으로 봐요.|신청을 <b>끝 시각으로 정렬</b>해 두면 t를 늘려 가며 한 번씩만 보면 돼요. 돈이 모두 같을 때는 빨리 끝나는 것부터 고르는 그리디도 되지만, 돈이 다르면 틀려요.",
 cpp="""int n, r;
cin >> n >> r;
vector<pair<int, pair<int, int> > > a(n);
for (int i = 0; i < n; i++) cin >> a[i].second.first >> a[i].first >> a[i].second.second;
sort(a.begin(), a.end());
vector<int> d(50001, 0);
int i = 0;
for (int t = 1; t <= 50000; t++) {
    d[t] = d[t - 1];
    while (i < n && a[i].first == t) {
        int before = max(0, a[i].second.first - r);
        d[t] = max(d[t], d[before] + a[i].second.second);
        i++;
    }
}
cout << d[50000] << endl;""",
 py="""n, r = map(int, input().split())
a = []
for _ in range(n):
    s, e, p = map(int, input().split())
    a.append((e, s, p))
a.sort()
d = [0] * 50001
i = 0
for t in range(1, 50001):
    d[t] = d[t - 1]
    while i < n and a[i][0] == t:
        e, s, p = a[i]
        d[t] = max(d[t], d[max(0, s - r)] + p)
        i += 1
print(d[50000])""")

# ---- 3회
def _f(s):      # 빈자리 덩어리의 길이로 계산한다
    n, k, t = s.split(); n, k = int(n), int(k); p = [i for i, x in enumerate(t) if x == "1"]
    if not p: return (n - 1) // (k + 1) + 1
    return p[0] // (k + 1) + (n - 1 - p[-1]) // (k + 1) + sum((y - x) // (k + 1) - 1 for x, y in zip(p, p[1:]))
def _seats(t, k): p = [i for i, x in enumerate(t) if x == "1"]; return all(y - x > k for x, y in zip(p, p[1:]))
def _b(s):
    n, k, t = s.split(); return max(sum(m) for m in itertools.product((0, 1), repeat=int(n)) if all(not (x and y == "1") for x, y in zip(m, t)) and _seats("".join("1" if x or y == "1" else "0" for x, y in zip(m, t)), int(k)))
def _st(n, k, p):
    t, w = "", 0
    for _ in range(n):
        if w <= 0 and R.random() < p: t += "1"; w = k
        else: t += "0"; w -= 1
    return f"{n} {k}\n{t}"
prob((3, 1), n="띄어 앉기", t="그리디", f=_f, b=_b, g=lambda: _st(ri(3, 9), ri(1, 3), .3),
 v=lambda s: (lambda n, k, t: (1 <= int(k) <= int(n) <= 10000 and len(t) == int(n) and set(t) <= set("01") and _seats(t, int(k)), "1" not in t, k == "1", True))(*s.split()),
 q="<p>긴 의자에 자리 N개가 한 줄로 있어요. 어느 두 사람 사이에도 <b>빈자리가 K개 이상</b> 있어야 해요. 벌써 앉아 있는 사람들은 이 약속을 지키고 있고, 자리를 옮기지 않아요.</p><p>약속을 지키면서 더 앉을 수 있는 사람의 수의 최댓값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 자리의 수 N과 K가 공백으로 나뉘어 주어져요.", "둘째 줄에 자리의 상태가 왼쪽부터 공백 없이 주어져요. 1은 사람이 있는 자리, 0은 빈자리예요."], o="더 앉을 수 있는 사람의 수의 최댓값을 출력해요.", lim=["1 ≤ K ≤ N ≤ 10000"],
 sub=[(20, "앉아 있는 사람이 없어요.", lambda: [f"{n} {k}\n{'0'*n}" for n, k in ((1, 1), (5, 2), (7, 2), (10, 10), (10000, 3), (9999, 500))]), (30, "K = 1", lambda: [_st(n, 1, p) for n, p in ((2, .5), (9, .3), (100, .1), (10000, .2), (10000, .01))] + ["1 1\n1"]), (50, "추가 조건이 없어요.", lambda: [_st(n, k, p) for n, k, p in ((12, 2, .2), (100, 4, .05), (10000, 3, .05), (10000, 50, .003), (10000, 2, .9), (9998, 7, .02))] + ["11 2\n00000100000"])],
 ex=[("10 2\n0001000000", "1번과 7번, 10번 자리에 앉으면 세 명이에요. 1번과 4번 사이에는 빈자리가 2개 있어요."), ("5 3\n00100", "양쪽 끝에 앉아도 사이에 빈자리가 1개뿐이에요.")],
 hint="왼쪽부터 보면서 앉을 수 있는 자리가 나오면 바로 앉혀 보세요.", sol="왼쪽부터 자리를 보며 앉을 수 있으면 바로 앉혀요. <b>되도록 왼쪽에</b> 앉힐수록 오른쪽에 자리가 많이 남으니 손해가 없어요.|어떤 자리에 앉으려면 왼쪽의 마지막 사람과도, 오른쪽의 첫 사람과도 K칸 넘게 떨어져야 해요. 왼쪽 사람의 자리는 `last`에 기억하고, 오른쪽 사람의 자리는 뒤에서부터 미리 구해 배열 `r`에 적어 둬요.|자리마다 오른쪽 K칸을 매번 살펴봐도 되지만 K가 크면 오래 걸릴 수 있어요.",
 cpp="""int n, k;
string s;
cin >> n >> k >> s;
vector<int> r(n + 1);
r[n] = 1000000;
for (int i = n - 1; i >= 0; i--) {
    if (s[i] == '1') r[i] = i;
    else r[i] = r[i + 1];
}
int last = -1000000, ans = 0;
for (int i = 0; i < n; i++) {
    if (s[i] == '1') last = i;
    else if (i - last > k && r[i] - i > k) {
        ans++;
        last = i;
    }
}
cout << ans << endl;""",
 py="""n, k = map(int, input().split())
s = input()
r = [0] * n + [10 ** 6]
for i in range(n - 1, -1, -1):
    r[i] = i if s[i] == "1" else r[i + 1]
last = -10 ** 6
ans = 0
for i in range(n):
    if s[i] == "1":
        last = i
    elif i - last > k and r[i] - i > k:
        ans += 1
        last = i
print(ans)""")
def _f(s):      # (글자, 이어진 수)를 쌓는다
    st = []
    for x in s.split()[1]:
        if st and st[-1][0] == x: st[-1][1] += 1
        else: st.append([x, 1])
        if st[-1][1] == 3: st.pop()
    return "".join(x * k for x, k in st) or "EMPTY"
def _b(s):
    t = ""
    for x in s.split()[1]:
        t += x
        for c in set(t): t = t.replace(c * 3, "")
    return t or "EMPTY"
def _nest(n, c="ABC"):      # 사라지는 덩어리를 안에 겹쳐 넣는다
    t = [R.choice(c) for _ in range(ri(0, min(n, 5)))]
    while len(t) + 3 <= n: i = ri(max(0, len(t) - 40), len(t)); t[i:i] = R.choice(c) * 3
    t += R.choices(c, k=n - len(t)); return f"{n}\n{''.join(t)}"
prob((3, 2), n="블록 세 개 뿅", t="스택", f=_f, b=_b, g=lambda: _nest(ri(1, 14), "AB"),
 v=lambda s: (lambda n, t: (1 <= int(n) <= 20000 and len(t) == int(n) and t.isalpha() and t.isupper() and t.isascii(), int(n) <= 3, len(set(t)) == 1, True))(*s.split()),
 q="<p>블록 N개를 차례대로 하나씩 떨어뜨려 <b>한 줄로 높이</b> 쌓아요. 블록에는 알파벳 대문자가 하나씩 적혀 있어요.</p><p>블록을 떨어뜨렸을 때 <b>맨 위의 세 블록이 모두 같은 글자</b>이면 그 세 블록이 뿅 하고 사라져요. 그다음 블록은 남은 탑 위에 떨어져요.</p><p>모든 블록을 떨어뜨린 뒤, 남은 탑의 글자를 <b>아래에서 위로</b> 출력하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 블록의 수 N이 주어져요.", "둘째 줄에 떨어뜨리는 차례대로 블록의 글자 N개가 공백 없이 주어져요."], o="남은 탑의 글자를 아래에서 위로 공백 없이 출력해요. 남은 블록이 없으면 EMPTY를 출력해요.", lim=["1 ≤ N ≤ 20000", "글자는 모두 알파벳 대문자예요."],
 sub=[(20, "N ≤ 3", lambda: ["1\nA", "2\nBB", "3\nCCC", "3\nABA", "3\nZZA"]), (25, "글자가 모두 같아요.", lambda: [f"{n}\n{c*n}" for n, c in ((4, "K"), (5, "A"), (6, "Q"), (19999, "Z"), (20000, "B"), (18000, "M"))]), (55, "추가 조건이 없어요.", lambda: [_nest(n, c) for n, c in ((15, "AB"), (99, "ABC"), (2000, "AB"), (20000, "ABCDEFGH"), (20000, "XY"))] + ["9\nABBCCCBAA", "12\nAABBCCCBAABB"])],
 ex=[("8\nABBCCCBD", "CCC가 사라지면 탑은 ABB예요. B가 떨어지면 BBB도 사라져요. 마지막에 D가 떨어져 AD가 남아요."), ("6\nXXYYYX", "YYY가 사라지고, X가 떨어져 XXX도 사라져요.")],
 hint="언제나 탑의 맨 위에서만 넣고 빼요. 어떤 자료구조와 닮았나요?", sol="맨 위에서만 넣고 빼니 스택이에요. 블록을 넣은 다음 맨 위 세 개가 같은지 보고, 같으면 세 개를 빼요.|문자열 `t`를 스택처럼 쓰면 편해요. 끝에 글자를 붙이고, 끝의 세 글자가 같으면 지워요. 블록마다 끝만 살펴보니 빨라요.|세 개를 뺀 다음에 또 살펴볼 필요는 없어요. 남은 탑은 새 블록이 떨어지기 전에 이미 확인한 모양이니까요.",
 cpp="""int n;
string s, t = "";
cin >> n >> s;
for (int i = 0; i < n; i++) {
    t += s[i];
    int k = t.size();
    if (k >= 3 && t[k - 1] == t[k - 2] && t[k - 2] == t[k - 3]) {
        t.pop_back();
        t.pop_back();
        t.pop_back();
    }
}
if (t == "") cout << "EMPTY" << endl;
else cout << t << endl;""",
 py="""n = int(input())
s = input()
t = []
for x in s:
    t.append(x)
    if len(t) >= 3 and t[-1] == t[-2] == t[-3]:
        t.pop()
        t.pop()
        t.pop()
print("".join(t) or "EMPTY")""")
def _slide(g, r, c, a, b):
    while 0 <= r + a < len(g) and 0 <= c + b < len(g[0]) and g[r + a][c + b] != "#": r += a; c += b
    return r, c
def _f(s):
    n, m, g = grid(s); q = at(g, "S"); d = {q[0]: 0}
    for r, c in q:
        for a, b in D4:
            p = _slide(g, r, c, a, b)
            if p not in d: d[p] = d[r, c] + 1; q.append(p)
    return d.get(at(g, "E")[0], -1)
def _b(s):      # 값이 더 바뀌지 않을 때까지 모든 칸을 고친다
    n, m, g = grid(s); d = {at(g, "S")[0]: 0}; ch = True
    while ch:
        ch = False
        for (r, c), x in list(d.items()):
            for a, b in D4:
                p = _slide(g, r, c, a, b)
                if d.get(p, 10 ** 9) > x + 1: d[p] = x + 1; ch = True
    return d.get(at(g, "E")[0], -1)
def _ice(n, m, p, far=True):      # S에서 멈출 수 있는 칸 가운데 가장 먼 칸에 E를 놓는다
    n, m, g = grid(put(n, m, ".#", "S", (1 - p, p))); q = at(g, "S"); d = {q[0]: 0}
    for r, c in q:
        for a, b in D4:
            t = _slide(g, r, c, a, b)
            if t not in d: d[t] = d[r, c] + 1; q.append(t)
    r, c = q[-1]; g = [list(x) for x in g]
    if len(q) == 1: return _ice(n, m, p)
    g[r][c] = "E"; return G(g)
prob((3, 3), n="얼음판 미끄러지기", t="너비 우선 탐색", f=_f, b=_b, g=lambda: put(ri(1, 5), ri(2, 5), ".#", "SE", (3, 1)),
 v=lambda s: (lambda n, m, g: (1 <= n <= 100 and 1 <= m <= 100 and len(g) == n and all(len(r) == m for r in g) and "".join(g).count("S") == 1 == "".join(g).count("E") and set("".join(g)) <= set("SE.#"), n == 1, "#" not in "".join(g), True))(*grid(s)),
 q="<p>세로 N칸, 가로 M칸인 얼음판에 펭귄이 있어요. 펭귄은 위, 아래, 왼쪽, 오른쪽 가운데 한 방향을 골라 미끄러져요. 한 번 미끄러지면 <b>벽이나 얼음판 끝에 막힐 때까지 멈추지 못해요</b>. 벽에 막히면 벽 바로 앞 칸에 멈춰요.</p><ul><li><code>S</code>는 펭귄이 처음 있는 칸, <code>E</code>는 물고기가 있는 칸이에요.</li><li><code>.</code>은 얼음, <code>#</code>은 벽이에요. S와 E가 있는 칸도 얼음이에요.</li></ul><p>펭귄은 물고기가 있는 칸에 <b>멈춰야</b> 물고기를 먹을 수 있어요. 지나가기만 하면 먹을 수 없어요. 미끄러지는 횟수의 최솟값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 N과 M이 공백으로 나뉘어 주어져요.", "다음 N줄에 얼음판의 모습이 M글자씩 공백 없이 주어져요."], o="미끄러지는 횟수의 최솟값을 출력해요. 물고기가 있는 칸에 멈출 수 없으면 -1을 출력해요.", lim=["1 ≤ N, M ≤ 100", "S와 E는 하나씩 있어요."],
 sub=[(15, "N = 1", lambda: ["1 5\nS...E", "1 6\nS..E..", "1 7\n.E#.S..", "1 8\nE..S..#.", "1 5\nE#S..", "1 6\n#E.S.#", "1 100\n" + "." * 50 + "S" + "." * 48 + "E"]), (25, "벽이 없어요.", lambda: ["3 4\n....\n.S..\n...E", "4 4\n.E..\n....\n.S..\n....", "3 3\nS..\n.E.\n...", "3 5\nE....\n.....\n..S..", "5 5\n.....\n....E\n.....\nS....\n....."] + [put(100, 100, ".", "SE")]), (60, "추가 조건이 없어요.", lambda: [_ice(n, m, p) for n, m, p in ((6, 6, .2), (20, 30, .1), (100, 100, .02), (100, 100, .1), (100, 100, .25))] + [put(100, 100, ".#", "SE", (9, 1)), "4 4\nS...\n....\n..E.\n..#."])],
 ex=[("4 5\nS...#\n.....\n.#..E\n...#.", "오른쪽, 아래, 오른쪽으로 미끄러져요. 아래로 갈 때 벽 때문에 셋째 줄에 멈춰요."), ("3 3\nS..\n.E.\n...", "벽이 없어서 가운데에는 멈출 수 없어요.")],
 hint="칸 하나를 움직이는 것이 아니라, 한 번 미끄러져 멈추는 것을 한 걸음으로 생각해요.", sol="멈출 수 있는 칸을 점으로, 한 번 미끄러지는 것을 선으로 보면 가장 적은 걸음을 찾는 너비 우선 탐색(BFS)이에요.|칸 (r, c)를 꺼내면 네 방향마다 다음 칸이 벽이나 바깥이 될 때까지 계속 나아가요. 멈춘 칸이 처음 온 칸이면 횟수를 1 늘려 적고 큐에 넣어요.|미끄러지는 <b>도중에 지나간 칸</b>에는 아무것도 적지 않아요. 지나간 칸에 적으면 멈출 수 없는 칸에서 방향을 바꾸게 되어 틀려요.",
 cpp="""int n, m;
cin >> n >> m;
vector<string> g(n);
for (int i = 0; i < n; i++) cin >> g[i];
vector<vector<int> > d(n, vector<int>(m, -1));
queue<pair<int, int> > q;
int er = 0, ec = 0;
for (int i = 0; i < n; i++)
    for (int j = 0; j < m; j++) {
        if (g[i][j] == 'S') {
            d[i][j] = 0;
            q.push(make_pair(i, j));
        }
        if (g[i][j] == 'E') {
            er = i;
            ec = j;
        }
    }
int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
while (!q.empty()) {
    int r = q.front().first, c = q.front().second;
    q.pop();
    for (int k = 0; k < 4; k++) {
        int y = r, x = c;
        while (y + dr[k] >= 0 && y + dr[k] < n && x + dc[k] >= 0 && x + dc[k] < m && g[y + dr[k]][x + dc[k]] != '#') {
            y += dr[k];
            x += dc[k];
        }
        if (d[y][x] == -1) {
            d[y][x] = d[r][c] + 1;
            q.push(make_pair(y, x));
        }
    }
}
cout << d[er][ec] << endl;""",
 py="""from collections import deque

n, m = map(int, input().split())
g = [input() for _ in range(n)]
d = [[-1] * m for _ in range(n)]
q = deque()
for i in range(n):
    for j in range(m):
        if g[i][j] == "S":
            d[i][j] = 0
            q.append((i, j))
        if g[i][j] == "E":
            er, ec = i, j
while q:
    r, c = q.popleft()
    for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        y, x = r, c
        while 0 <= y + a < n and 0 <= x + b < m and g[y + a][x + b] != "#":
            y += a
            x += b
        if d[y][x] == -1:
            d[y][x] = d[r][c] + 1
            q.append((y, x))
print(d[er][ec])""")
MOD = 1000007
def _f(s):      # 뒤에서부터 센다
    n, k, t = s.split(); n, k = int(n), int(k); w = [0] * n + [1]
    for i in range(n - 1, -1, -1):
        if t[i] == "0": w[i] = w[i + 1]; continue
        w[i] = sum(w[j] for j in range(i + 1, min(n, i + 4) + 1) if int(t[i:j]) <= k) % MOD
    return w[0]
def _b(s):
    n, k, t = s.split(); n = int(n); c = 0
    for m in range(1 << (n - 1)):
        p = [0] + [i for i in range(1, n) if m >> (i - 1) & 1] + [n]; w = [t[a:b] for a, b in zip(p, p[1:])]; c += all((x == "0" or x[0] != "0") and int(x) <= int(k) for x in w)
    return c % MOD
_dg = lambda n, k, c="0123456789": f"{n} {k}\n{''.join(R.choices(c, k=n))}"
prob((3, 4), n="비밀 번호 띠 자르기", t="동적 계획법", f=_f, b=_b, g=lambda: _dg(ri(1, 9), ri(9, 300), "01239"),
 v=lambda s: (lambda n, k, t: (1 <= int(n) <= 5000 and 9 <= int(k) <= 1000 and len(t) == int(n) and t.isdigit(), int(n) <= 3, int(n) <= 15, int(k) <= 99, True))(*s.split()),
 q="<p>숫자 N개가 붙어 있는 종이띠가 있어요. 띠를 잘라 여러 조각으로 나누면 조각마다 수가 하나씩 생겨요. 자르지 않고 한 조각으로 두어도 돼요. 조각의 수는 다음 약속을 지켜야 해요.</p><ul><li>조각의 수는 <b>K 이하</b>예요.</li><li>조각은 <b>0으로 시작할 수 없어요</b>. 단, 숫자 0 하나만 있는 조각은 괜찮아요. 그러니까 0은 되지만 05나 00은 안 돼요.</li></ul><p>띠를 자르는 방법이 몇 가지인지 구해 <b>1000007로 나눈 나머지</b>를 출력하는 프로그램을 작성해 주세요. 자르는 곳이 하나라도 다르면 다른 방법이에요.</p>",
 i=["첫째 줄에 숫자의 개수 N과 K가 공백으로 나뉘어 주어져요.", "둘째 줄에 띠에 적힌 숫자 N개가 공백 없이 주어져요."], o="자르는 방법의 수를 1000007로 나눈 나머지를 출력해요.", lim=["1 ≤ N ≤ 5000", "9 ≤ K ≤ 1000"],
 sub=[(10, "N ≤ 3", lambda: ["1 9\n0", "2 30\n31", "2 31\n31", "2 99\n05", "3 1000\n999", "3 100\n100", "3 50\n101"]), (25, "N ≤ 15", lambda: [_dg(8, 200), _dg(15, 1000, "123"), _dg(15, 99), _dg(15, 1000), "4 1000\n1000"]), (25, "K ≤ 99", lambda: [_dg(20, 26, "0123"), _dg(5000, 99), _dg(5000, 45, "12345"), _dg(4999, 9)]), (40, "추가 조건이 없어요.", lambda: [_dg(40, 500), _dg(5000, 1000), _dg(5000, 1000, "01"), _dg(5000, 365, "1234"), _dg(5000, 100)])],
 ex=[("4 50\n1203", "1|2|0|3, 12|0|3, 1|20|3의 세 가지예요. 03은 0으로 시작해서 안 돼요."), ("3 1000\n111", "1|1|1, 11|1, 1|11, 111의 네 가지예요.")],
 hint="마지막 조각을 먼저 정해 보세요. 마지막 조각을 떼어 내면 더 짧은 띠를 자르는 문제가 남아요.", sol="`w[i]`를 앞의 숫자 i개를 자르는 방법의 수라고 해요. 숫자가 하나도 없을 때는 `w[0] = 1`이에요.|마지막 조각의 길이는 K가 1000 이하이니 4까지만 보면 돼요. 마지막 조각이 j번째 다음부터 i번째까지이고 약속을 지키면 `w[i]`에 `w[j]`를 더해요.|방법의 수가 아주 커지니 <b>더할 때마다</b> 1000007로 나눈 나머지만 남겨요. 마지막에 한 번만 나누면 그 전에 수가 넘쳐서 틀려요.",
 cpp="""int n, k;
string s;
cin >> n >> k >> s;
vector<int> w(n + 1, 0);
w[0] = 1;
for (int i = 1; i <= n; i++) {
    int num = 0, ten = 1;
    for (int j = i - 1; j >= 0 && j >= i - 4; j--) {
        num += (s[j] - '0') * ten;
        ten *= 10;
        if (num > k) break;
        if (s[j] == '0' && i - j > 1) continue;
        w[i] = (w[i] + w[j]) % 1000007;
    }
}
cout << w[n] << endl;""",
 py="""n, k = map(int, input().split())
s = input()
w = [0] * (n + 1)
w[0] = 1
for i in range(1, n + 1):
    for j in range(max(0, i - 4), i):
        if s[j] == "0" and i - j > 1:
            continue
        if int(s[j:i]) <= k:
            w[i] = (w[i] + w[j]) % 1000007
print(w[n])""")

# ---- 4회
def _f(s): n, *a = ints(s); m = sum(a) // n; return sum(abs(sum(a[:i]) - m * i) for i in range(1, n))
def _b(s):
    n, *a = ints(s); t = (sum(a) // n,) * n; now = {tuple(a)}; seen = set(now); d = 0
    while t not in now:
        nx = set()
        for x in now:
            for i in range(n):
                for j in (i - 1, i + 1):
                    if x[i] and 0 <= j < n: y = list(x); y[i] -= 1; y[j] += 1; nx.add(tuple(y))
        now = nx - seen; seen |= now; d += 1
    return d
def _cd(n, a, b):
    x = arr(n, a, b)
    while sum(x) % n:
        i = ri(0, n - 1); x[i] += (x[i] < b)
        if min(x) == b: break
    return f"{n}\n{J(x)}"
prob((4, 1), n="사탕 똑같이 나누기", t="누적 합", f=_f, b=_b, g=lambda: _cd(ri(2, 4), 0, 4),
 v=lambda s: (lambda n, *a: (2 <= n <= 1000 and len(a) == n and 0 <= min(a) <= max(a) <= 1000 and sum(a) % n == 0, n == 2, sum(x > 0 for x in a) == 1, True))(*ints(s)),
 q="<p>상자 N개가 한 줄로 놓여 있고, 상자마다 사탕이 들어 있어요. 한 번에 <b>사탕 한 개</b>를 <b>바로 옆 상자</b>로 옮길 수 있어요.</p><p>모든 상자의 사탕 수를 똑같게 만들려면 적어도 몇 번 옮겨야 하는지 구하는 프로그램을 작성해 주세요. 사탕은 언제나 똑같이 나눌 수 있는 만큼 주어져요.</p>",
 i=["첫째 줄에 상자의 수 N이 주어져요.", "둘째 줄에 상자에 든 사탕의 수 N개가 왼쪽부터 공백으로 나뉘어 주어져요."], o="옮기는 횟수의 최솟값을 출력해요.", lim=["2 ≤ N ≤ 1000", "0 ≤ 상자 하나에 든 사탕의 수 ≤ 1000", "사탕을 모두 더한 수는 N으로 나누어떨어져요."],
 sub=[(20, "N = 2", lambda: ["2\n3 7", "2\n1000 0", "2\n5 5", "2\n9 1"]), (30, "상자 하나에만 사탕이 있고, 나머지 상자는 비어 있어요.", lambda: [f"{n}\n{J([c * (i == p) for i in range(n)])}" for n, p, c in ((3, 1, 6), (5, 0, 10), (5, 3, 20), (1000, 999, 1000), (500, 200, 1000), (7, 6, 7))]), (50, "추가 조건이 없어요.", lambda: [_cd(n, a, b) for n, a, b in ((4, 0, 9), (30, 0, 100), (999, 0, 1000), (1000, 0, 1000), (1000, 3, 9))] + [f"1000\n{J([1000] * 500 + [0] * 500)}"])],
 ex=[("4\n1 6 3 2", "모두 3개가 되어야 해요. 둘째 상자에서 첫째로 2개, 셋째로 1개를 옮기고, 셋째에서 넷째로 1개를 옮겨요."), ("3\n0 0 3", "셋째 상자의 사탕 2개를 둘째로 옮기고, 그중 1개를 첫째로 옮겨요.")],
 hint="첫 번째와 두 번째 상자 사이의 틈을 보세요. 이 틈으로 사탕이 적어도 몇 개 지나가야 할까요?", sol="똑같이 나눈 수를 `avg`라고 해요. 앞의 상자 i개에는 모두 `avg * i`개가 있어야 해요.|지금 앞의 i개에 든 사탕의 합과 `avg * i`의 차이만큼은 <b>i번째 상자와 다음 상자 사이</b>를 꼭 지나가야 해요. 많으면 오른쪽으로 나가고, 모자라면 왼쪽으로 들어와요.|모든 틈에서 이 차이를 더하면 답이에요. 차이는 절댓값으로 더해야 해요.",
 cpp="""int n, a[1000], total = 0;
cin >> n;
for (int i = 0; i < n; i++) {
    cin >> a[i];
    total += a[i];
}
int avg = total / n, now = 0, ans = 0;
for (int i = 0; i < n; i++) {
    now += a[i] - avg;
    ans += abs(now);
}
cout << ans << endl;""",
 py="""n = int(input())
a = list(map(int, input().split()))
avg = sum(a) // n
now = 0
ans = 0
for x in a:
    now += x - avg
    ans += abs(now)
print(ans)""")
_two = lambda a: list(zip(a[::2], a[1::2]))
def _f(s):      # 오면 +1, 가면 -1. 같은 시각이면 가는 것 먼저
    n, *a = ints(s); c = b = t = 0
    for x, k in sorted([(x, 1) for x in a[::2]] + [(y, -1) for y in a[1::2]]):
        c += k
        if c > b: b, t = c, x
    return f"{b} {t}"
def _b(s): n, *a = ints(s); c, t = min((-sum(x <= t < y for x, y in _two(a)), t) for t in range(max(a))); return f"{-c} {t}"
def _tb(n, M, w):
    o = []
    for _ in range(n): x = ri(0, M - 1); o.append((x, min(M, x + ri(1, w))))
    return f"{n}\n{rows(o)}"
prob((4, 2), n="수영장 튜브", t="정렬", f=_f, b=_b, g=lambda: _tb(ri(1, 7), 15, 6),
 v=lambda s: (lambda n, *a: (1 <= n <= 5000 and len(a) == 2 * n and all(0 <= x < y <= 10 ** 9 for x, y in _two(a)), n <= 2, max(a) <= 1000, True))(*ints(s)),
 q="<p>수영장에 손님 N명이 와요. 손님마다 온 시각 S와 가는 시각 E가 정해져 있고, 수영장에 있는 동안 튜브를 <b>하나씩</b> 빌려요. 갈 때 돌려준 튜브는 <b>같은 시각</b>에 온 손님이 바로 빌릴 수 있어요.</p><p>모든 손님에게 튜브를 빌려주려면 튜브가 적어도 몇 개 있어야 하는지, 그리고 그만큼의 튜브를 한꺼번에 쓰게 되는 <b>첫 시각</b>은 언제인지 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 손님의 수 N이 주어져요.", "다음 N줄에 손님 한 명의 S와 E가 공백으로 나뉘어 주어져요."], o="필요한 튜브의 수와 첫 시각을 공백으로 나누어 한 줄에 출력해요.", lim=["1 ≤ N ≤ 5000", "0 ≤ S < E ≤ 1000000000", "주어지는 수는 모두 정수예요."],
 sub=[(15, "N ≤ 2", lambda: ["1\n5 9", "2\n0 4\n4 8", "2\n4 8\n0 5", "2\n3 9\n3 4", "2\n10 1000000000\n0 7"]), (35, "모든 시각이 1000 이하예요.", lambda: [_tb(6, 20, 9), _tb(100, 1000, 200), _tb(5000, 1000, 30), _tb(5000, 1000, 1000)]), (50, "추가 조건이 없어요.", lambda: [_tb(50, 10 ** 9, 10 ** 8), _tb(5000, 10 ** 9, 10 ** 7), _tb(5000, 10 ** 9, 10 ** 9), _tb(5000, 2000, 5), "4\n0 1000000000\n5 7\n7 9\n8 10"])],
 ex=[("4\n1 5\n3 8\n5 9\n4 6", "4시에 첫째, 둘째, 넷째 손님이 함께 있어요. 5시에는 첫째 손님이 가고 셋째 손님이 와서 그대로 3명이에요."), ("2\n0 3\n3 7", "첫째 손님이 돌려준 튜브를 둘째 손님이 바로 빌려요.")],
 hint="튜브를 쓰는 사람 수가 늘어나는 때는 누군가 온 시각뿐이에요.", sol="온 시각만 모아 정렬하고, 가는 시각도 따로 정렬해요. 누가 가는지는 몰라도 돼요. <b>몇 명</b>이 왔고 몇 명이 갔는지만 중요하니까요.|온 시각을 빠른 것부터 보면서, 그 시각까지(같은 시각도) 간 사람을 세요. (온 사람 수) − (간 사람 수)가 지금 튜브의 수예요. 지금까지의 최댓값보다 <b>클 때만</b> 값과 시각을 바꾸면 첫 시각이 남아요.|시각이 10억까지라서 시각마다 칸을 만드는 방법은 두 번째 부분문제까지만 돼요.",
 cpp="""int n;
cin >> n;
vector<int> s(n), e(n);
for (int i = 0; i < n; i++) cin >> s[i] >> e[i];
sort(s.begin(), s.end());
sort(e.begin(), e.end());
int j = 0, best = 0, when = 0;
for (int i = 0; i < n; i++) {
    while (e[j] <= s[i]) j++;
    int now = i + 1 - j;
    if (now > best) {
        best = now;
        when = s[i];
    }
}
cout << best << " " << when << endl;""",
 py="""n = int(input())
s = []
e = []
for _ in range(n):
    a, b = map(int, input().split())
    s.append(a)
    e.append(b)
s.sort()
e.sort()
j = best = when = 0
for i in range(n):
    while e[j] <= s[i]:
        j += 1
    now = i + 1 - j
    if now > best:
        best = now
        when = s[i]
print(best, when)""")
_job = lambda s: (lambda n, m, *a: (n, a[:n], _two(a[n:])))(*ints(s))
def _f(s):      # 먼저 할 일이 모두 끝난 일부터 차례로
    n, t, e = _job(s); deg = [0] * (n + 1); F = [[] for _ in range(n + 1)]; st = [0] * (n + 1)
    for a, b in e: F[a].append(b); deg[b] += 1
    q = [i for i in range(1, n + 1) if not deg[i]]
    for x in q:
        for y in F[x]:
            st[y] = max(st[y], st[x] + t[x - 1]); deg[y] -= 1
            if not deg[y]: q.append(y)
    assert len(q) == n; return max(st[i] + t[i - 1] for i in range(1, n + 1))
def _b(s): n, t, e = _job(s); go = lambda x: t[x - 1] + max([go(a) for a, b in e if b == x], default=0); return max(map(go, range(1, n + 1)))
def _jb(n, m, sh=True, w=1000, near=0):
    p = list(range(1, n + 1)); s = set(); m = min(m, n * (n - 1) // 2)
    if sh: R.shuffle(p)
    if near: s = {(i, i + 1) for i in range(n - 1)}
    while len(s) < m: a = ri(0, n - 2); s.add((a, ri(a + 1, min(n - 1, a + near) if near else n - 1)))
    s = [(p[a], p[b]) for a, b in sorted(s)]; R.shuffle(s); return f"{n} {len(s)}\n{J(arr(n, 1, w))}" + ("\n" + rows(s) if s else "")
prob((4, 3), n="김밥 잔치 준비", t="위상 정렬", f=_f, b=_b, g=lambda: _jb(ri(2, 7), ri(0, 9), True, 9),
 v=lambda s: (lambda n, t, e: (1 <= n <= 1000 and len(e) <= 5000 and len(t) == n and 1 <= min(t) <= max(t) <= 1000 and len(set(e)) == len(e) and all(1 <= a <= n and 1 <= b <= n and a != b for a, b in e), not e, all(a < b for a, b in e), True))(*_job(s)),
 q="<p>김밥 잔치를 준비하려면 일 N개를 해야 해요. i번 일을 하는 데는 T<sub>i</sub>분이 걸려요. 밥을 지어야 밥을 식힐 수 있듯이, <b>먼저 끝내야 하는 일</b>이 정해진 것도 있어요.</p><p>친구가 아주 많아서, 할 수 있는 일은 <b>몇 개든 한꺼번에</b> 할 수 있어요. 어떤 일은 먼저 끝내야 하는 일이 모두 끝나면 바로 시작할 수 있어요.</p><p>모든 일을 끝내는 데 걸리는 시간의 최솟값을 구하는 프로그램을 작성해 주세요. 모든 일을 끝낼 수 없는 경우는 주어지지 않아요.</p>",
 i=["첫째 줄에 일의 수 N과 약속의 수 M이 공백으로 나뉘어 주어져요.", "둘째 줄에 T₁부터 Tₙ까지 N개의 수가 공백으로 나뉘어 주어져요.", "다음 M줄에 약속 하나를 나타내는 두 수 A와 B가 공백으로 나뉘어 주어져요. A번 일을 끝내야 B번 일을 시작할 수 있다는 뜻이에요. 같은 약속은 한 번만 나와요."], o="모든 일을 끝내는 데 걸리는 시간의 최솟값을 분 단위로 출력해요.", lim=["1 ≤ N ≤ 1000", "0 ≤ M ≤ 5000", "1 ≤ T ≤ 1000", "주어지는 수는 모두 정수예요."],
 sub=[(15, "M = 0", lambda: ["1 0\n7", _jb(5, 0), _jb(1000, 0)]), (35, "모든 약속에서 A가 B보다 작아요.", lambda: [_jb(5, 6, False, 20), _jb(100, 300, False), _jb(1000, 5000, False), _jb(1000, 3000, False, 1000, 5)]), (50, "추가 조건이 없어요.", lambda: [_jb(7, 9, True, 30), _jb(200, 400), _jb(1000, 5000), _jb(1000, 5000, True, 1000, 9), "4 3\n1 1 1 1\n4 3\n3 2\n2 1", "1000 999\n" + J([1000] * 1000) + "\n" + rows((i + 1, i) for i in range(1, 1000))])],
 ex=[("5 4\n3 10 2 4 5\n1 3\n3 4\n2 4\n4 5", "4번은 3번(5분)과 2번(10분)이 모두 끝난 10분에 시작해 14분에 끝나요. 5번은 19분에 끝나요."), ("3 1\n8 2 3\n3 2", "1번 일이 가장 오래 걸려요. 그동안 3번과 2번을 끝내요.")],
 hint="일마다 시작할 수 있는 시각을 적어 보세요. 먼저 끝내야 하는 일 가운데 가장 늦게 끝나는 것으로 정해져요.", sol="일마다 아직 끝나지 않은 '먼저 할 일'의 수를 `left`에 적어요. `left`가 0인 일을 큐에 넣고 시작해요.|큐에서 일 x를 꺼내면 끝나는 시각을 알 수 있어요. x 다음에 할 일 y마다 시작 시각을 <b>둘 중 늦은 시각</b>으로 고치고 `left`를 1 줄여요. 0이 되면 y의 시작 시각이 정해진 것이니 큐에 넣어요.|이렇게 먼저 할 일부터 차례를 정하는 방법을 위상 정렬이라고 해요. A가 언제나 B보다 작으면 번호 차례로 보기만 해도 되지만, 마지막 부분문제에서는 틀려요.",
 cpp="""int n, m;
cin >> n >> m;
vector<int> t(n + 1), left(n + 1, 0), start(n + 1, 0);
vector<vector<int> > after(n + 1);
for (int i = 1; i <= n; i++) cin >> t[i];
for (int i = 0; i < m; i++) {
    int a, b;
    cin >> a >> b;
    after[a].push_back(b);
    left[b]++;
}
queue<int> q;
for (int i = 1; i <= n; i++)
    if (left[i] == 0) q.push(i);
int ans = 0;
while (!q.empty()) {
    int x = q.front();
    q.pop();
    int fin = start[x] + t[x];
    ans = max(ans, fin);
    for (int i = 0; i < (int)after[x].size(); i++) {
        int y = after[x][i];
        start[y] = max(start[y], fin);
        left[y]--;
        if (left[y] == 0) q.push(y);
    }
}
cout << ans << endl;""",
 py="""from collections import deque

n, m = map(int, input().split())
t = [0] + list(map(int, input().split()))
after = [[] for _ in range(n + 1)]
left = [0] * (n + 1)
start = [0] * (n + 1)
for _ in range(m):
    a, b = map(int, input().split())
    after[a].append(b)
    left[b] += 1
q = deque(i for i in range(1, n + 1) if left[i] == 0)
ans = 0
while q:
    x = q.popleft()
    fin = start[x] + t[x]
    ans = max(ans, fin)
    for y in after[x]:
        start[y] = max(start[y], fin)
        left[y] -= 1
        if left[y] == 0:
            q.append(y)
print(ans)""")
_hg = lambda s: (lambda n, m, *a: [a[i * m:i * m + m] for i in range(n)])(*ints(s))
def _f(s):      # 높이 차이가 작은 틈부터 이어, 처음 칸과 마지막 칸이 이어지는 때를 찾는다
    g = _hg(s); n, m = len(g), len(g[0]); p = list(range(n * m))
    def find(x):
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    for d, a, b in sorted([(abs(g[r][c] - g[r + 1][c]), r * m + c, r * m + m + c) for r in range(n - 1) for c in range(m)] + [(abs(g[r][c] - g[r][c + 1]), r * m + c, r * m + c + 1) for r in range(n) for c in range(m - 1)]):
        p[find(a)] = find(b)
        if find(0) == find(n * m - 1): return d
def _b(s):
    g = _hg(s); n, m = len(g), len(g[0]); best = [10 ** 9]
    def go(r, c, seen, w):
        if w >= best[0]: return
        if (r, c) == (n - 1, m - 1): best[0] = w; return
        for a, b in D4:
            y, x = r + a, c + b
            if 0 <= y < n and 0 <= x < m and (y, x) not in seen: go(y, x, seen | {(y, x)}, max(w, abs(g[r][c] - g[y][x])))
    go(0, 0, {(0, 0)}, 0); return best[0]
_ht = lambda n, m, a, b: f"{n} {m}\n{rows(arr(m, a, b) for _ in range(n))}"
def _hill(n, m, st):      # 이웃끼리 비슷한 언덕
    g = [[500] * m for _ in range(n)]
    for r in range(n):
        for c in range(m): g[r][c] = max(0, min(1000, (g[r - 1][c] if r else g[r][c - 1]) + ri(-st, st)))
    return f"{n} {m}\n{rows(g)}"
def _road(n, m):      # 돌아가는 길만 낮고, 길 옆은 높다
    g = snake(n, m, ".", "."); return f"{n} {m}\n" + rows([[ri(900, 1000) if x == "#" else ri(0, 60) for x in l] for l in g])
prob((4, 4), n="수레 끌고 언덕 넘기", t="이분 탐색과 너비 우선 탐색", f=_f, b=_b, g=lambda: _ht(ri(1, 3), ri(2, 4), 0, 9),
 v=lambda s: (lambda g: (1 <= len(g) <= 70 and 1 <= len(g[0]) <= 70 and len(g) * len(g[0]) >= 2 and all(0 <= x <= 1000 for r in g for x in r), len(g) == 1, max(map(max, g)) <= 1, len(g) <= 10 and len(g[0]) <= 10, True))(_hg(s)),
 q="<p>세로 N칸, 가로 M칸으로 나뉜 언덕이 있어요. 칸마다 높이가 적혀 있어요. 수레를 끌고 <b>왼쪽 위 칸</b>에서 <b>오른쪽 아래 칸</b>까지 가려고 해요. 한 번에 위, 아래, 왼쪽, 오른쪽의 이웃한 칸으로 움직여요.</p><p>이웃한 칸으로 갈 때마다 두 칸의 <b>높이 차이</b>만큼 힘이 들어요. 오르막도 내리막도 똑같이 힘이 들어요. 어떤 길의 <b>힘든 정도</b>는 그 길에서 가장 힘들었던 한 번의 높이 차이예요. 힘든 정도의 최솟값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 N과 M이 공백으로 나뉘어 주어져요.", "다음 N줄에 칸의 높이가 M개씩 공백으로 나뉘어 주어져요."], o="힘든 정도의 최솟값을 출력해요.", lim=["1 ≤ N, M ≤ 70", "N × M ≥ 2", "0 ≤ 높이 ≤ 1000", "주어지는 수는 모두 정수예요."],
 sub=[(10, "N = 1", lambda: [_ht(1, 2, 0, 9), _ht(1, 6, 0, 100), _ht(1, 70, 0, 1000), "1 4\n5 5 5 5"]), (25, "높이는 모두 0 또는 1이에요.", lambda: [_ht(3, 3, 0, 1), "3 3\n0 1 0\n0 1 0\n0 0 0", "3 3\n1 1 0\n0 1 1\n0 0 1", "70 70\n" + "\n".join(J(1 if x == "#" else 0 for x in l) for l in snake(69, 70, ".", ".") + [["."] * 70]), _ht(70, 70, 0, 1)]), (25, "N, M ≤ 10", lambda: [_ht(4, 5, 0, 30), _ht(10, 10, 0, 1000), _hill(10, 9, 100), _road(9, 10)]), (40, "추가 조건이 없어요.", lambda: [_ht(70, 70, 0, 1000), _hill(70, 70, 60), _road(69, 70), _ht(70, 3, 0, 1000)])],
 ex=[("3 3\n1 5 6\n2 9 7\n3 4 6", "1 → 2 → 3 → 4 → 6으로 가면 가장 힘든 때가 4에서 6으로 갈 때의 2예요."), ("2 2\n0 9\n4 5", "0 → 4 → 5로 가면 4, 0 → 9 → 5로 가면 9예요.")],
 hint="답을 X라고 정해 놓고, 높이 차이가 X 이하인 곳으로만 다녀서 갈 수 있는지 물어보세요.", sol="'높이 차이가 X 이하인 이웃으로만 움직여 끝까지 갈 수 있을까?'는 너비 우선 탐색(BFS)으로 쉽게 알 수 있어요.|X로 갈 수 있으면 X보다 큰 수로도 갈 수 있어요. 그래서 업다운 게임처럼 <b>이분 탐색</b>으로 갈 수 있는 가장 작은 X를 찾아요. 0부터 1000까지이니 10번쯤이면 끝나요.|칸을 한 번 지나갈 때의 힘을 모두 더하는 문제가 아니에요. 오른쪽과 아래로만 가는 방법도 돌아가는 길을 놓쳐서 틀려요.",
 top="""int n, m, h[100][100];

bool can(int x) {
    vector<vector<bool> > v(n, vector<bool>(m, false));
    queue<pair<int, int> > q;
    v[0][0] = true;
    q.push(make_pair(0, 0));
    int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
    while (!q.empty()) {
        int r = q.front().first, c = q.front().second;
        q.pop();
        for (int k = 0; k < 4; k++) {
            int nr = r + dr[k], nc = c + dc[k];
            if (nr < 0 || nr >= n || nc < 0 || nc >= m || v[nr][nc]) continue;
            if (abs(h[r][c] - h[nr][nc]) > x) continue;
            v[nr][nc] = true;
            q.push(make_pair(nr, nc));
        }
    }
    return v[n - 1][m - 1];
}
""",
 cpp="""cin >> n >> m;
for (int i = 0; i < n; i++)
    for (int j = 0; j < m; j++) cin >> h[i][j];
int lo = 0, hi = 1000;
while (lo < hi) {
    int mid = (lo + hi) / 2;
    if (can(mid)) hi = mid;
    else lo = mid + 1;
}
cout << lo << endl;""",
 py="""from collections import deque

n, m = map(int, input().split())
h = [list(map(int, input().split())) for _ in range(n)]

def can(x):
    v = [[False] * m for _ in range(n)]
    v[0][0] = True
    q = deque([(0, 0)])
    while q:
        r, c = q.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < n and 0 <= nc < m and not v[nr][nc] and abs(h[r][c] - h[nr][nc]) <= x:
                v[nr][nc] = True
                q.append((nr, nc))
    return v[n - 1][m - 1]

lo, hi = 0, 1000
while lo < hi:
    mid = (lo + hi) // 2
    if can(mid):
        hi = mid
    else:
        lo = mid + 1
print(lo)""")

# ---- 5회
def _f(s):      # 나머지마다 가장 큰 합
    n, *a = ints(s); d = {0: 0}
    for x in a:
        for r, v in list(d.items()): d[(r + x) % 3] = max(d.get((r + x) % 3, 0), v + x)
    return d[0]
def _b(s): n, *a = ints(s); return max(t for t in (sum(x for i, x in enumerate(a) if m >> i & 1) for m in range(1 << n)) if t % 3 == 0)
prob((5, 1), n="세 모둠 구슬", t="나머지와 그리디", f=_f, b=_b, g=lambda: _ar(ri(1, 8), 1, 12),
 v=lambda s: (lambda n, *a: (1 <= n <= 1000 and len(a) == n and 1 <= min(a) <= max(a) <= 1000, n <= 2, all(x % 3 == 1 for x in a), True))(*ints(s)),
 q="<p>구슬 주머니가 N개 있어요. 주머니를 <b>뜯지 않고 통째로</b> 몇 개 골라서, 고른 주머니의 구슬을 모두 섞은 다음 <b>세 모둠에 똑같이 남김없이</b> 나누어 주려고 해요.</p><p>고른 주머니에 든 구슬의 수를 모두 더한 값의 최댓값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 주머니의 수 N이 주어져요.", "둘째 줄에 주머니마다 든 구슬의 수 N개가 공백으로 나뉘어 주어져요."], o="구슬 수의 합의 최댓값을 출력해요. 한 주머니도 고를 수 없으면 0을 출력해요.", lim=["1 ≤ N ≤ 1000", "1 ≤ 주머니 하나에 든 구슬의 수 ≤ 1000", "주어지는 수는 모두 정수예요."],
 sub=[(20, "N ≤ 2", lambda: ["1\n4", "1\n9", "2\n4 5", "2\n4 7", "2\n6 8", "2\n999 3"]), (30, "모든 주머니의 구슬 수는 3으로 나누면 1이 남아요.", lambda: [f"{n}\n{J(3 * x + 1 for x in arr(n, 0, 333))}" for n in (3, 4, 5, 998, 1000)]), (50, "추가 조건이 없어요.", lambda: [_ar(n, 1, m) for n, m in ((5, 20), (100, 1000), (1000, 1000), (999, 1000), (998, 500))] + ["4\n2 2 3 900", "5\n100 2 5 300 900", "5\n1 500 500 3 3", "3\n7 7 3"])],
 ex=[("5\n4 6 7 5 3", "모두 더하면 25예요. 4가 든 주머니를 빼면 21이에요."), ("3\n8 5 6", "모두 더하면 19예요. 1이 남는 주머니가 없어서, 2씩 남는 8과 5를 빼요.")],
 hint="모든 주머니를 고른 다음, 되도록 조금만 빼는 방법을 생각해 보세요.", sol="모두 더한 합을 3으로 나눈 나머지 r을 구해요. r이 0이면 합이 바로 답이에요.|나머지를 없애는 방법은 두 가지예요. 나머지가 <b>r인 주머니 하나</b>를 빼거나, 나머지가 <b>3 − r인 주머니 둘</b>을 빼요. 어느 쪽이든 구슬이 가장 적은 주머니를 빼야 해요.|두 방법 가운데 빼는 구슬이 적은 쪽을 골라요. 주머니 하나를 빼는 것이 늘 좋은 것은 아니에요. 그런 주머니가 없을 수도 있으니 처음에는 아주 큰 수를 적어 둬요.",
 cpp="""int n;
cin >> n;
vector<int> a(n);
int sum = 0;
for (int i = 0; i < n; i++) {
    cin >> a[i];
    sum += a[i];
}
sort(a.begin(), a.end());
int r = sum % 3, one = 10000000, two = 0, cnt = 0;
for (int i = n - 1; i >= 0; i--)
    if (a[i] % 3 == r) one = a[i];
for (int i = 0; i < n; i++)
    if (a[i] % 3 == 3 - r && cnt < 2) {
        two += a[i];
        cnt++;
    }
if (cnt < 2) two = 10000000;
if (r == 0) cout << sum << endl;
else cout << sum - min(one, two) << endl;""",
 py="""n = int(input())
a = sorted(map(int, input().split()))
total = sum(a)
r = total % 3
if r == 0:
    print(total)
else:
    one = [x for x in a if x % 3 == r]
    two = [x for x in a if x % 3 == 3 - r]
    cut = 10 ** 9
    if len(one) >= 1:
        cut = one[0]
    if len(two) >= 2:
        cut = min(cut, two[0] + two[1])
    print(total - cut)""")
def _f(s):
    n, m, *a = ints(s); T = _two(a); lo, hi = 0, 1001000 * 1000
    while hi - lo > 1:
        x = (lo + hi) // 2
        if sum((x - w) // t for w, t in T if x > w) >= m: hi = x
        else: lo = x
    return hi
def _b(s):
    n, m, *a = ints(s); return sorted(w + t * i for w, t in _two(a) for i in range(1, m + 1))[m - 1]
_fb = lambda n, m, w, a, b: f"{n} {m}\n{rows((ri(0, w), ri(a, b)) for _ in range(n))}"
prob((5, 2), n="붕어빵 기계", t="이분 탐색", f=_f, b=_b, g=lambda: _fb(ri(1, 4), ri(1, 9), 9, 1, 7),
 v=lambda s: (lambda n, m, *a: (1 <= n <= 1000 and 1 <= m <= 10 ** 6 and len(a) == 2 * n and all(0 <= w <= 1000 and 1 <= t <= 1000 for w, t in _two(a)), n == 1, P[5, 2]["f"](s) <= 1000, True))(*ints(s)),
 q="<p>붕어빵 기계가 N대 있어요. i번 기계는 켜고 나서 <b>W<sub>i</sub>초 동안 데운 다음</b>, 붕어빵을 <b>T<sub>i</sub>초마다 하나씩</b> 만들어요. 그러니까 첫 붕어빵은 W<sub>i</sub> + T<sub>i</sub>초에, 두 번째 붕어빵은 W<sub>i</sub> + 2 × T<sub>i</sub>초에 나와요.</p><p>모든 기계를 0초에 한꺼번에 켜요. 붕어빵이 모두 합해 <b>M개 이상</b> 나오는 가장 빠른 시각을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 기계의 수 N과 필요한 붕어빵의 수 M이 공백으로 나뉘어 주어져요.", "다음 N줄에 기계 하나의 W와 T가 공백으로 나뉘어 주어져요."], o="붕어빵이 M개 이상 나오는 가장 빠른 시각을 초 단위로 출력해요.", lim=["1 ≤ N ≤ 1000", "1 ≤ M ≤ 1000000", "0 ≤ W ≤ 1000", "1 ≤ T ≤ 1000", "주어지는 수는 모두 정수예요."],
 sub=[(15, "N = 1", lambda: ["1 1\n0 1", "1 5\n10 3", "1 1000000\n1000 1000", "1 777\n0 13"]), (35, "답이 1000 이하예요.", lambda: [_fb(3, 10, 20, 1, 9), _fb(10, 300, 100, 5, 30), _fb(1000, 5000, 500, 20, 200), "2 3\n900 1\n0 300"]), (50, "추가 조건이 없어요.", lambda: [_fb(5, 100000, 1000, 1, 1000), _fb(1000, 1000000, 1000, 900, 1000), _fb(1000, 1000000, 0, 1, 1000), _fb(100, 1000000, 1000, 500, 1000), "2 1000000\n1000 1000\n0 999"])],
 ex=[("2 5\n4 2\n0 3", "9초까지 첫째 기계는 6초와 8초에 2개, 둘째 기계는 3초, 6초, 9초에 3개를 만들어요."), ("1 3\n10 5", "15초, 20초, 25초에 하나씩 나와요.")],
 hint="시각 x를 하나 정하면, x초까지 나온 붕어빵의 수는 기계마다 나눗셈 한 번으로 구할 수 있어요.", sol="x초까지 i번 기계가 만든 수는 x가 W보다 클 때 `(x - W) / T`의 몫이에요. x가 W 이하이면 0이에요.|시각이 늦을수록 붕어빵은 늘기만 해요. 그래서 M개가 넘는 가장 빠른 시각을 <b>이분 탐색</b>으로 찾을 수 있어요. 가장 늦은 답은 1000 + 1000 × 1000000이에요.|1초씩 늘려 가면 두 번째 부분문제까지만 맞아요. 또 모두 더하면 수가 int를 넘을 수 있으니, M개를 넘는 순간 세기를 멈추거나 `long long`을 써요.",
 cpp="""int n, m, w[1000], t[1000];
cin >> n >> m;
for (int i = 0; i < n; i++) cin >> w[i] >> t[i];
int lo = 0, hi = 1000001000;
while (lo < hi) {
    int mid = (lo + hi) / 2;
    long long cnt = 0;
    for (int i = 0; i < n; i++)
        if (mid > w[i]) cnt += (mid - w[i]) / t[i];
    if (cnt >= m) hi = mid;
    else lo = mid + 1;
}
cout << lo << endl;""",
 py="""n, m = map(int, input().split())
a = [tuple(map(int, input().split())) for _ in range(n)]
lo, hi = 0, 1000001000
while lo < hi:
    mid = (lo + hi) // 2
    cnt = 0
    for w, t in a:
        if mid > w:
            cnt += (mid - w) // t
    if cnt >= m:
        hi = mid
    else:
        lo = mid + 1
print(lo)""")
def _f(s):
    n, m, g = grid(s); d = bfs(g, at(g, "L"), lambda c: c != "#"); H = at(g, "H"); return f"{max((d[h] for h in H if h in d), default=0)} {sum(h not in d for h in H)}"
def _b(s):      # 집마다 따로 탐색한다
    n, m, g = grid(s); far = no = 0
    for h in at(g, "H"):
        d = bfs(g, [h], lambda c: c != "#"); x = [d[l] for l in at(g, "L") if l in d]
        if x: far = max(far, min(x))
        else: no += 1
    return f"{far} {no}"
def _lib():
    g = snake(199, 200, "L", "H"); g[100][77] = "L"; return G(g)
prob((5, 3), n="도서관에서 가장 먼 집", t="너비 우선 탐색", f=_f, b=_b, g=lambda: put(ri(1, 5), ri(2, 5), ".#LH", "LH", (4, 4, 1, 2)),
 v=lambda s: (lambda n, m, g: (1 <= n <= 200 and 1 <= m <= 200 and len(g) == n and all(len(r) == m for r in g) and {"L", "H"} <= set("".join(g)) <= set("LH.#"), n == 1, "".join(g).count("L") == 1, True))(*grid(s)),
 q="<p>마을 지도가 세로 N칸, 가로 M칸으로 그려져 있어요.</p><ul><li><code>L</code>은 도서관, <code>H</code>는 집, <code>.</code>은 길이에요. 모두 지나갈 수 있어요.</li><li><code>#</code>은 강이라 지나갈 수 없어요.</li></ul><p>사람은 위, 아래, 왼쪽, 오른쪽으로 한 칸씩 움직이고, 집마다 <b>가장 가까운 도서관</b>에 가요. 도서관까지 가장 멀리 가야 하는 집은 몇 칸을 움직이는지, 그리고 <b>어느 도서관에도 갈 수 없는 집</b>은 몇 채인지 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 N과 M이 공백으로 나뉘어 주어져요.", "다음 N줄에 지도가 M글자씩 공백 없이 주어져요. 도서관과 집은 하나 이상씩 있어요."], o="도서관에 갈 수 있는 집들이 움직이는 칸 수의 최댓값과, 도서관에 갈 수 없는 집의 수를 공백으로 나누어 한 줄에 출력해요. 도서관에 갈 수 있는 집이 하나도 없으면 최댓값은 0으로 출력해요.", lim=["1 ≤ N, M ≤ 200"],
 sub=[(15, "N = 1", lambda: ["1 2\nHL", "1 7\nH..L..H", "1 9\nH#H.L...H", "1 5\nL#H.H", "1 12\nL.H...H..L.H", "1 200\nL" + "H" * 198 + "L"]), (30, "도서관은 하나뿐이에요.", lambda: [put(n, m, ".#H", "LH", w) for n, m, w in ((5, 5, (4, 2, 2)), (40, 30, (6, 2, 2)), (200, 200, (7, 2, 1)))] + [G(snake(199, 200, "L", "H"))]), (55, "추가 조건이 없어요.", lambda: [put(n, m, ".#LH", "LH", w) for n, m, w in ((6, 6, (5, 4, 1, 3)), (200, 200, (700, 290, 1, 9)), (200, 200, (2, 1, 3, 4)), (150, 200, (50, 40, 1, 9)))] + [_lib()])],
 ex=[("4 5\nL..H.\n.##.#\nH...H\n#H#L.", "맨 아랫줄의 집은 어느 도서관까지 가도 4칸이에요. 나머지 집은 3칸, 2칸, 2칸이에요."), ("2 4\nH#L.\n##.H", "왼쪽 위 집은 강에 막혀 있어요. 오른쪽 아래 집은 2칸이에요.")],
 hint="집마다 도서관을 찾아가면 같은 길을 여러 번 살펴요. 거꾸로 도서관에서 출발하면 어떨까요?", sol="거꾸로 <b>모든 도서관에서 한꺼번에</b> 출발하는 너비 우선 탐색(BFS)을 해요. 도서관 칸을 모두 거리 0으로 적고 처음부터 큐에 넣어 둬요.|그러면 칸마다 처음 적히는 거리가 가장 가까운 도서관까지의 거리예요. 여러 곳에서 물결이 퍼지다가 먼저 닿은 물결의 값이 남는 것과 같아요.|탐색이 끝나면 집을 모두 살펴 거리가 적힌 집은 최댓값을 구하고, 적히지 않은 집은 세요. 도서관마다 따로 탐색하면 도서관이 많을 때 너무 오래 걸려요.",
 cpp="""int n, m;
cin >> n >> m;
vector<string> g(n);
for (int i = 0; i < n; i++) cin >> g[i];
vector<vector<int> > d(n, vector<int>(m, -1));
queue<pair<int, int> > q;
for (int i = 0; i < n; i++)
    for (int j = 0; j < m; j++)
        if (g[i][j] == 'L') {
            d[i][j] = 0;
            q.push(make_pair(i, j));
        }
int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
while (!q.empty()) {
    int r = q.front().first, c = q.front().second;
    q.pop();
    for (int k = 0; k < 4; k++) {
        int nr = r + dr[k], nc = c + dc[k];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
        if (g[nr][nc] == '#' || d[nr][nc] != -1) continue;
        d[nr][nc] = d[r][c] + 1;
        q.push(make_pair(nr, nc));
    }
}
int far = 0, no = 0;
for (int i = 0; i < n; i++)
    for (int j = 0; j < m; j++)
        if (g[i][j] == 'H') {
            if (d[i][j] == -1) no++;
            else far = max(far, d[i][j]);
        }
cout << far << " " << no << endl;""",
 py="""from collections import deque

n, m = map(int, input().split())
g = [input() for _ in range(n)]
d = [[-1] * m for _ in range(n)]
q = deque()
for i in range(n):
    for j in range(m):
        if g[i][j] == "L":
            d[i][j] = 0
            q.append((i, j))
while q:
    r, c = q.popleft()
    for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
        if 0 <= nr < n and 0 <= nc < m and g[nr][nc] != "#" and d[nr][nc] == -1:
            d[nr][nc] = d[r][c] + 1
            q.append((nr, nc))
far = no = 0
for i in range(n):
    for j in range(m):
        if g[i][j] == "H":
            if d[i][j] == -1:
                no += 1
            else:
                far = max(far, d[i][j])
print(far, no)""")
def _f(s):      # 남은 카드에서 지금 차례가 얻는 가장 큰 점수. 짧은 것부터
    n, *a = ints(s); S = [0, *itertools.accumulate(a)]; d1, d2 = [0] * (n + 1), a[:]
    for k in range(2, n + 1): d1, d2 = d2, [S[i + k] - S[i] - min(d2[i], d2[i + 1], d1[i], d1[i + 2]) for i in range(n - k + 1)]
    return d2[0]
def _b(s):
    n, *a = ints(s)
    def go(t): return 0 if not t else max(x + sum(u) - go(u) for x, u in ((t[0], t[1:]), (t[-1], t[:-1]), (sum(t[:2]), t[2:]), (sum(t[-2:]), t[:-2])))
    return go(a)
prob((5, 4), n="양 끝 카드 가져가기", t="구간 동적 계획법", f=_f, b=_b, g=lambda: _ar(ri(1, 8), 1, 20),
 v=lambda s: (lambda n, *a: (1 <= n <= 500 and len(a) == n and 1 <= min(a) <= max(a) <= 1000, n <= 2, n == 3, n <= 10, True))(*ints(s)),
 q="<p>점수가 적힌 카드 N장이 한 줄로 놓여 있어요. 민서와 준호가 번갈아 카드를 가져가고, <b>민서가 먼저</b> 해요.</p><p>자기 차례에는 <b>왼쪽 끝이나 오른쪽 끝</b> 가운데 한쪽을 골라, 그쪽 끝에서 카드를 <b>1장 또는 2장</b> 가져가요. 한 차례에 양쪽 끝에서 한 장씩 가져갈 수는 없어요. 카드가 1장만 남았으면 그 1장을 가져가요. 카드가 모두 없어지면 끝나요.</p><p>두 사람 모두 자기 점수의 합을 가장 크게 하려고 해요. 이때 <b>민서가 얻는 점수</b>를 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 카드의 수 N이 주어져요.", "둘째 줄에 카드에 적힌 점수 N개가 왼쪽부터 공백으로 나뉘어 주어져요."], o="민서가 얻는 점수의 합을 출력해요.", lim=["1 ≤ N ≤ 500", "1 ≤ 카드의 점수 ≤ 1000", "주어지는 수는 모두 정수예요."],
 sub=[(10, "N ≤ 2", lambda: ["1\n7", "2\n3 9", "2\n1000 1000", "1\n1000"]), (20, "N = 3", lambda: ["3\n1 2 3", "3\n9 1 1", "3\n1 9 1", "3\n1 1 9", "3\n5 100 7"]), (30, "N ≤ 10", lambda: [_ar(n, 1, m) for n, m in ((4, 10), (6, 30), (9, 1000), (10, 1000), (10, 3))] + ["4\n1 1 100 100"]), (40, "추가 조건이 없어요.", lambda: [_ar(n, 1, m) for n, m in ((40, 1000), (499, 1000), (500, 1000), (500, 2), (300, 50))] + [f"500\n{J([1, 1, 1000, 1] * 125)}"])],
 ex=[("4\n2 9 1 3", "왼쪽에서 두 장을 가져가면 11점이에요. 남은 1과 3은 준호가 가져가요."), ("5\n3 1 8 1 4", "민서가 3과 1을 가져가면 준호가 8과 1을, 민서가 4를 가져가서 8점이에요. 더 좋은 방법은 없어요.")],
 hint="카드가 1장, 2장 남았을 때의 답부터 적고, 더 긴 줄의 답을 짧은 줄의 답으로 구해 보세요.", sol="`d[l][r]`를 l번부터 r번 카드만 남았을 때 <b>지금 차례인 사람</b>이 앞으로 얻는 가장 큰 점수라고 해요.|내가 가져가고 나면 상대가 지금 차례가 돼요. 상대는 남은 카드에서 `d`만큼 얻으니, 내 점수는 (l번부터 r번까지의 합) − (상대가 얻는 점수)예요. 네 가지 방법 가운데 상대가 <b>가장 적게</b> 얻는 것을 골라요.|짧은 줄부터 차례로 표를 채워요. 지금 가장 큰 점수를 가져가는 방법은 상대에게 더 좋은 카드를 내줄 수 있어서 틀려요. 모두 가져가면 상대는 0점이에요.",
 top="""int a[502], s[502], d[503][503];
""",
 cpp="""int n;
cin >> n;
for (int i = 1; i <= n; i++) {
    cin >> a[i];
    s[i] = s[i - 1] + a[i];
}
for (int len = 1; len <= n; len++)
    for (int l = 1; l + len - 1 <= n; l++) {
        int r = l + len - 1, other = 0;
        if (len > 2) {
            other = min(d[l + 1][r], d[l][r - 1]);
            other = min(other, min(d[l + 2][r], d[l][r - 2]));
        }
        d[l][r] = s[r] - s[l - 1] - other;
    }
cout << d[1][n] << endl;""",
 py="""n = int(input())
a = list(map(int, input().split()))
s = [0]
for x in a:
    s.append(s[-1] + x)
d = [[0] * (n + 1) for _ in range(n + 1)]
for length in range(1, n + 1):
    for l in range(n - length + 1):
        r = l + length
        other = 0
        if length > 2:
            other = min(d[l + 1][r], d[l][r - 1], d[l + 2][r], d[l][r - 2])
        d[l][r] = s[r] - s[l] - other
print(d[0][n])""")

# ---- 6회
prob((6, 1), n="화살표 팻말", t="누적 개수 세기", f=lambda s: (lambda t: min(t[:i].count("R") + t[i:].count("L") for i in range(len(t) + 1)) if len(t) <= 300 else _sg(t))(s.split()[1]),
 b=lambda s: (lambda t: min(sum(x != y for x, y in zip(t, "L" * i + "R" * (len(t) - i))) for i in range(len(t) + 1)))(s.split()[1]), g=lambda: _lr(ri(1, 9), .5),
 v=lambda s: (lambda n, t: (1 <= int(n) <= 10000 and len(t) == int(n) and set(t) <= set("LR"), int(n) <= 3, t.count("L") == 1, True))(*s.split()),
 q="<p>복도에 팻말 N개가 한 줄로 서 있어요. 팻말마다 왼쪽 화살표 <code>L</code>이나 오른쪽 화살표 <code>R</code>이 그려져 있어요.</p><p>복도의 어느 한 곳을 정해 <b>그 왼쪽의 팻말은 모두 L, 그 오른쪽의 팻말은 모두 R</b>이 되게 하려고 해요. 정하는 곳은 맨 왼쪽 끝이나 맨 오른쪽 끝이어도 돼요. 그러면 모든 팻말이 L이거나 모든 팻말이 R이에요.</p><p>화살표를 바꾸어야 하는 팻말의 수의 최솟값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 팻말의 수 N이 주어져요.", "둘째 줄에 팻말의 화살표 N개가 왼쪽부터 공백 없이 주어져요."], o="바꾸어야 하는 팻말의 수의 최솟값을 출력해요.", lim=["1 ≤ N ≤ 10000"],
 sub=[(20, "N ≤ 3", lambda: ["1\nR", "2\nRL", "3\nLRL", "3\nRLL", "3\nLLR", "3\nRRL"]), (30, "L인 팻말은 하나뿐이에요.", lambda: ["1\nL", "6\nRRRLRR", "5\nLRRRR", "10000\n" + "R" * 9999 + "L"]), (50, "추가 조건이 없어요.", lambda: [_lr(12, .5), _lr(200, .4), _lr(10000, .5), _lr(10000, .97), "10000\n" + "R" * 5000 + "L" * 5000, "9000\n" + "".join(R.choices("LR", (4, 1), k=5000) + R.choices("LR", (1, 4), k=4000))])],
 ex=[("7\nLRLLRLR", "넷째 팻말 뒤를 정하면 둘째와 여섯째 팻말만 바꾸면 돼요."), ("3\nRRR", "맨 왼쪽 끝을 정하면 바꿀 것이 없어요.")],
 hint="정하는 곳을 하나 고르면, 왼쪽에 있는 R의 수와 오른쪽에 있는 L의 수를 더한 것이 답의 후보예요.", sol="정하는 곳은 N + 1군데예요. 곳마다 팻말을 모두 다시 세면 오래 걸려요.|처음에는 맨 왼쪽 끝을 정한 것으로 보고 <b>L의 수</b>를 모두 세요. 정하는 곳을 오른쪽으로 한 칸 옮길 때, 지나간 팻말이 L이면 이제 바꾸지 않아도 되니 1을 빼고, R이면 바꾸어야 하니 1을 더해요.|이렇게 한 번 훑으며 가장 작은 값을 기억하면 끝나요. 맨 왼쪽 끝의 값도 후보에 넣는 것을 잊지 마세요.",
 cpp="""int n, now = 0;
string s;
cin >> n >> s;
for (int i = 0; i < n; i++)
    if (s[i] == 'L') now++;
int best = now;
for (int i = 0; i < n; i++) {
    if (s[i] == 'L') now--;
    else now++;
    best = min(best, now);
}
cout << best << endl;""",
 py="""n = int(input())
s = input()
now = s.count("L")
best = now
for x in s:
    if x == "L":
        now -= 1
    else:
        now += 1
    best = min(best, now)
print(best)""")
_lr = lambda n, p: f"{n}\n" + "".join("L" if R.random() < p else "R" for _ in range(n))
_sg = lambda t: min(itertools.accumulate((-1 if x == "L" else 1 for x in t), initial=t.count("L")))
def _b(s):
    n, m, *a = ints(s); a.sort(); best = 10 ** 9
    for p in itertools.product(range(m), repeat=n):
        c = [0] * m; t = 0
        for x, y in zip(a, p): c[y] += x; t += c[y]
        best = min(best, t)
    return best
prob((6, 2), n="계산대 여러 개", t="그리디와 정렬", f=lambda s: (lambda n, m, *a: sum(x * (i // m + 1) for i, x in enumerate(sorted(a, reverse=True))))(*ints(s)), b=_b, g=lambda: _fl(ri(1, 5), ri(1, 3), 9),
 v=lambda s: (lambda n, m, *a: (1 <= n <= 5000 and 1 <= m <= 5000 and len(a) == n and 1 <= min(a) <= max(a) <= 100, m == 1, len(set(a)) == 1, True))(*ints(s)),
 q="<p>가게에 손님 N명과 계산대 M개가 있어요. 손님마다 계산하는 데 걸리는 시간이 정해져 있어요. 계산대 하나는 <b>한 번에 한 명</b>만 계산하고, 한 명이 끝나면 바로 다음 손님을 계산해요.</p><p>어느 손님을 어느 계산대에 몇 번째로 세울지는 마음대로 정해요. 손님마다 <b>자기 계산이 끝나는 시각</b>을 적었을 때, 그 시각을 모두 더한 값의 최솟값을 구하는 프로그램을 작성해 주세요. 처음 시각은 0이에요.</p>",
 i=["첫째 줄에 손님의 수 N과 계산대의 수 M이 공백으로 나뉘어 주어져요.", "둘째 줄에 손님마다 계산하는 데 걸리는 시간 N개가 공백으로 나뉘어 주어져요."], o="계산이 끝나는 시각의 합의 최솟값을 출력해요.", lim=["1 ≤ N, M ≤ 5000", "1 ≤ 걸리는 시간 ≤ 100", "주어지는 수는 모두 정수예요."],
 sub=[(30, "M = 1", lambda: [_fl(1, 1, 9), _fl(3, 1, 20), _fl(500, 1, 100), _fl(5000, 1, 100)]), (20, "걸리는 시간이 모두 같아요.", lambda: [f"{n} {m}\n{J([t] * n)}" for n, m, t in ((5, 2, 3), (6, 3, 1), (5000, 7, 100), (10, 20, 9))]), (50, "추가 조건이 없어요.", lambda: [_fl(7, 3, 20), _fl(10, 4, 100), _fl(5000, 2, 100), _fl(4999, 13, 100), _fl(300, 5000, 100), "4 3\n1 1 1 9"])],
 ex=[("5 2\n4 1 3 2 5", "한 계산대에 1, 3, 5를 세우면 1 + 4 + 9 = 14, 다른 계산대에 2, 4를 세우면 2 + 6 = 8이에요."), ("3 5\n7 2 9", "모두 기다리지 않고 바로 계산해요.")],
 hint="한 계산대에서 맨 앞에 선 손님의 시간은 뒤에 선 모든 손님의 시각에도 더해져요.", sol="계산대에서 맨 뒤에 선 손님의 시간은 합에 1번만 들어가요. 뒤에서 두 번째는 2번, 뒤에서 세 번째는 3번 들어가요.|그러니 <b>오래 걸리는 손님일수록 뒤에</b> 세워야 해요. 1번만 들어가는 자리는 계산대마다 하나씩 M개, 2번 들어가는 자리도 M개예요.|시간을 큰 수부터 정렬하고, i번째(0부터 셈)에 `i / M + 1`을 곱해 모두 더해요.",
 cpp="""int n, m;
cin >> n >> m;
vector<int> a(n);
for (int i = 0; i < n; i++) cin >> a[i];
sort(a.begin(), a.end());
reverse(a.begin(), a.end());
int ans = 0;
for (int i = 0; i < n; i++) ans += a[i] * (i / m + 1);
cout << ans << endl;""",
 py="""n, m = map(int, input().split())
a = list(map(int, input().split()))
a.sort(reverse=True)
ans = 0
for i in range(n):
    ans += a[i] * (i // m + 1)
print(ans)""")
_rev = lambda x: int(str(x)[::-1])
def _f(s):
    a, b, k, *x = ints(s); d = {a: 0}; x = set(x); q = [a]
    for u in q:
        if u == b: return d[u]
        for w in (u + 1, u * 2, _rev(u)):
            if w <= 9999 and w not in d and w not in x: d[w] = d[u] + 1; q.append(w)
    return -1
def _b(s):      # 누른 횟수마다 나올 수 있는 수를 모두 모은다
    a, b, k, *x = ints(s); now = {a}; seen = {a}; t = 0
    while now:
        if b in now: return t
        now = {w for u in now for w in (u + 1, u + u, _rev(u)) if w < 10000} - set(x) - seen; seen |= now; t += 1
    return -1
_nb = lambda a, b, x: f"{a} {b} {len(x)}\n{J(x)}"
def _nr(lo, hi, k, ok, m=9999):      # 답이 ok에 맞는 입력을 찾는다
    while 1:
        a, b = arr(2, 1, m); x = R.sample([i for i in range(1, 10000) if i not in (a, b)], k); s = _nb(a, b, x)
        if lo <= _f0(s) <= hi and ok(a, b): return s
_f0 = _f
prob((6, 3), n="숫자 변신 버튼", t="너비 우선 탐색", f=_f, b=_b, g=lambda: (lambda a, b: _nb(a, b, R.sample([i for i in range(1, 60) if i not in (a, b)], ri(1, 25))))(ri(1, 30), ri(1, 60)),
 v=lambda s: (lambda a, b, k, *x: (1 <= a <= 9999 and 1 <= b <= 9999 and 1 <= k <= 100 and len(x) == k == len(set(x)) and all(1 <= i <= 9999 for i in x) and a not in x and b not in x, _f0(s) in (0, 1), 0 <= _f0(s) <= 7, True))(*ints(s)),
 q="<p>화면에 수 A가 적혀 있고 버튼이 세 개 있어요.</p><ul><li><b>더하기</b>: 수에 1을 더해요.</li><li><b>두 배</b>: 수에 2를 곱해요.</li><li><b>뒤집기</b>: 숫자를 거꾸로 읽은 수로 바꿔요. 123은 321이 되고, 120은 021이니까 21이 돼요.</li></ul><p>화면의 수는 <b>9999를 넘을 수 없어요</b>. 또 화면에 나오면 안 되는 <b>금지된 수</b>가 K개 있어요. 9999를 넘거나 금지된 수가 되는 버튼은 누를 수 없어요.</p><p>화면의 수를 B로 만들려면 버튼을 적어도 몇 번 눌러야 하는지 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 A, B, K가 공백으로 나뉘어 주어져요.", "둘째 줄에 금지된 수 K개가 공백으로 나뉘어 주어져요. A와 B는 금지된 수가 아니고, 같은 수는 한 번만 나와요."], o="버튼을 누르는 횟수의 최솟값을 출력해요. B를 만들 수 없으면 -1을 출력해요.", lim=["1 ≤ A, B ≤ 9999", "1 ≤ K ≤ 100", "1 ≤ 금지된 수 ≤ 9999", "주어지는 수는 모두 정수예요."],
 sub=[(20, "답은 0 또는 1이에요.", lambda: ["7 7 1\n8", "45 54 2\n46 90", "9 10 1\n18", "600 1200 3\n6 601 700", "120 21 1\n121", "4999 9998 1\n5000"]), (30, "B를 만들 수 있고, 답은 7 이하예요.", lambda: [_nr(3, 5, 20, lambda a, b: 1, 300), _nr(6, 7, 100, lambda a, b: a > b, 2000), _nr(5, 7, 100, lambda a, b: a < b), _nr(7, 7, 50, lambda a, b: 1)]), (50, "추가 조건이 없어요.", lambda: [_nr(11, 14, 100, lambda a, b: 1), _nr(13, 99, 100, lambda a, b: 1), _nr(10, 99, 100, lambda a, b: a > b), _nr(12, 99, 1, lambda a, b: 1), "5 100 2\n6 10", "1 9999 3\n2 5 7", "1 9999 3\n9998 4 3"])],
 ex=[("12 43 2\n13 44", "12를 뒤집으면 21, 두 배 하면 42, 1을 더하면 43이에요."), ("3 5 2\n4 6", "3에서 더하기나 두 배를 누르면 금지된 수가 되고, 뒤집어도 3이에요.")],
 hint="수 하나를 점이라고 생각하고, 버튼을 누르면 다른 점으로 간다고 생각해 보세요.", sol="칸을 돌아다니는 미로처럼, 수 1부터 9999까지를 점으로 보고 너비 우선 탐색(BFS)을 해요. 버튼 한 번이 한 걸음이에요.|`d[x]`에 x를 만드는 가장 적은 횟수를 적어요. 수를 하나 꺼내 세 버튼을 눌러 보고, 9999 이하이고 금지되지 않았고 처음 나온 수이면 횟수를 적고 큐에 넣어요.|뒤집기는 10으로 나눈 나머지를 차례로 이어 붙이면 돼요. 한 번 나온 수를 다시 넣지 않아야 끝없이 돌지 않아요.",
 cpp="""int a, b, k;
cin >> a >> b >> k;
vector<int> d(10000, -1);
for (int i = 0; i < k; i++) {
    int x;
    cin >> x;
    d[x] = -2;
}
queue<int> q;
d[a] = 0;
q.push(a);
while (!q.empty()) {
    int x = q.front();
    q.pop();
    int rev = 0;
    for (int t = x; t > 0; t /= 10) rev = rev * 10 + t % 10;
    int to[3] = {x + 1, x * 2, rev};
    for (int i = 0; i < 3; i++)
        if (to[i] <= 9999 && d[to[i]] == -1) {
            d[to[i]] = d[x] + 1;
            q.push(to[i]);
        }
}
cout << d[b] << endl;""",
 py="""from collections import deque

a, b, k = map(int, input().split())
d = [-1] * 10000
for x in map(int, input().split()):
    d[x] = -2
d[a] = 0
q = deque([a])
while q:
    x = q.popleft()
    for y in (x + 1, x * 2, int(str(x)[::-1])):
        if y <= 9999 and d[y] == -1:
            d[y] = d[x] + 1
            q.append(y)
print(d[b])""")
def _kg(s): n, m, k, *a = ints(s); return n, m, k, [a[i * m:i * m + m] for i in range(n)]
def _f(s):      # (칸, 온 방향, 꺾은 수)마다 가장 큰 합을 앞으로 밀어 준다
    n, m, k, g = _kg(s); d = {(0, 0, w, 0): g[0][0] for w in (0, 1)}
    for r in range(n):
        for c in range(m):
            for w in (0, 1):
                for t in range(min(k, r + c) + 1):
                    x = d.get((r, c, w, t))
                    if x is None: continue
                    for w2, y, z in ((0, r, c + 1), (1, r + 1, c)):
                        p = y, z, w2, t + (w2 != w)
                        if y < n and z < m and p[3] <= k: d[p] = max(d.get(p, 0), x + g[y][z])
    return max(x for p, x in d.items() if p[:2] == (n - 1, m - 1))
def _b(s):
    n, m, k, g = _kg(s); best = 0
    for D in itertools.combinations(range(n + m - 2), n - 1):
        w = [i in D for i in range(n + m - 2)]; r = c = 0; t = g[0][0]
        for x in w: r += x; c += not x; t += g[r][c]
        if sum(x != y for x, y in zip(w, w[1:])) <= k: best = max(best, t)
    return best
_ck = lambda n, m, k, h=100: f"{n} {m} {k}\n{rows(arr(m, 0, h) for _ in range(n))}"
prob((6, 4), n="조금만 꺾는 길", t="동적 계획법", f=_f, b=_b, g=lambda: _ck(ri(2, 5), ri(2, 5), ri(1, 5), 9),
 v=lambda s: (lambda n, m, k, g: (2 <= n <= 30 and 2 <= m <= 30 and 1 <= k <= 60 and all(len(r) == m and all(0 <= x <= 100 for x in r) for r in g), k == 1, k >= n + m, n <= 7 and m <= 7, True))(*_kg(s)),
 q="<p>세로 N칸, 가로 M칸인 밭의 칸마다 딸기가 있어요. 로봇이 <b>왼쪽 위 칸</b>에서 출발해 <b>오른쪽 아래 칸</b>까지 가며, 지나간 칸의 딸기를 모두 따요. 처음 칸과 마지막 칸의 딸기도 따요.</p><p>로봇은 한 번에 <b>오른쪽이나 아래</b>로 한 칸씩만 움직여요. 오른쪽으로 가다가 아래로 가거나, 아래로 가다가 오른쪽으로 가면 <b>한 번 꺾은 것</b>이에요. 처음에 어느 쪽으로 출발하든 그것은 꺾은 것이 아니에요.</p><p>로봇은 <b>K번까지만</b> 꺾을 수 있어요. 딸 수 있는 딸기 수의 최댓값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 N, M, K가 공백으로 나뉘어 주어져요.", "다음 N줄에 칸마다 있는 딸기의 수가 M개씩 공백으로 나뉘어 주어져요."], o="딸 수 있는 딸기 수의 최댓값을 출력해요.", lim=["2 ≤ N, M ≤ 30", "1 ≤ K ≤ 60", "0 ≤ 칸 하나의 딸기 수 ≤ 100", "주어지는 수는 모두 정수예요."],
 sub=[(15, "K = 1", lambda: [_ck(2, 2, 1), _ck(3, 5, 1), _ck(30, 30, 1), _ck(2, 30, 1)]), (25, "K ≥ N + M", lambda: [_ck(2, 3, 5), _ck(6, 5, 20), _ck(30, 30, 60), _ck(25, 30, 55)]), (20, "N, M ≤ 7", lambda: [_ck(4, 4, 2), _ck(7, 7, 3), _ck(7, 6, 5), _ck(7, 7, 2)]), (40, "추가 조건이 없어요.", lambda: [_ck(30, 30, 2), _ck(30, 30, 9), _ck(30, 29, 25), _ck(20, 30, 4), _ck(30, 30, 15, 3)])],
 ex=[("3 4 2\n1 1 9 1\n1 1 9 1\n1 1 9 1", "오른쪽으로 두 칸, 아래로 두 칸, 오른쪽으로 한 칸 가면 두 번 꺾고 1 + 1 + 9 + 9 + 9 + 1개를 따요."), ("2 2 1\n5 3\n8 5", "아래로 갔다가 오른쪽으로 가면 18개예요.")],
 hint="같은 칸에 왔더라도 어느 쪽에서 왔는지, 지금까지 몇 번 꺾었는지에 따라 앞으로 할 수 있는 일이 달라요.", sol="칸마다 답을 하나만 적으면 부족해요. `d[r][c][w][t]`를 (r, c) 칸에 <b>w 방향으로 들어왔고 t번 꺾었을 때</b>의 가장 많은 딸기 수라고 해요. w가 0이면 오른쪽, 1이면 아래예요.|오른쪽으로 들어왔다면 바로 왼쪽 칸에서 온 거예요. 왼쪽 칸에도 오른쪽으로 들어왔으면 꺾은 수가 같고, 아래로 들어왔으면 하나 적어요. 그래서 `d[r][c][0][t] = max(d[r][c-1][0][t], d[r][c-1][1][t-1]) + 딸기`예요. 아래로 들어온 때도 똑같이 생각해요.|올 수 없는 곳에는 아주 작은 수를 적어 두고, 마지막 칸의 값 가운데 가장 큰 것을 골라요.",
 top="""int d[31][31][2][62];
""",
 cpp="""int n, m, k, best = 0;
cin >> n >> m >> k;
for (int r = 0; r < n; r++)
    for (int c = 0; c < m; c++) {
        int x;
        cin >> x;
        for (int t = 0; t <= k; t++) {
            int a = -1000000, b = -1000000;
            if (r == 0 && c == 0 && t == 0) a = b = 0;
            if (c > 0) a = max(a, d[r][c - 1][0][t]);
            if (c > 0 && t > 0) a = max(a, d[r][c - 1][1][t - 1]);
            if (r > 0) b = max(b, d[r - 1][c][1][t]);
            if (r > 0 && t > 0) b = max(b, d[r - 1][c][0][t - 1]);
            d[r][c][0][t] = a + x;
            d[r][c][1][t] = b + x;
            if (r == n - 1 && c == m - 1) best = max(best, max(a, b) + x);
        }
    }
cout << best << endl;""",
 py="""n, m, k = map(int, input().split())
g = [list(map(int, input().split())) for _ in range(n)]
no = [-10 ** 6] * (k + 2)
right = [[no] * (m + 1) for _ in range(n + 1)]
down = [[no] * (m + 1) for _ in range(n + 1)]
# 꺾은 수 t의 값은 t + 1번 칸에 적어요. 맨 앞 칸은 언제나 아주 작은 수예요
for r in range(n):
    for c in range(m):
        x = g[r][c]
        if r == 0 and c == 0:
            right[0][0] = down[0][0] = [-10 ** 6, x] + [-10 ** 6] * k
            continue
        a, b = right[r][c - 1], down[r][c - 1]
        if c > 0:
            right[r][c] = [-10 ** 6] + [max(a[t], b[t - 1]) + x for t in range(1, k + 2)]
        a, b = right[r - 1][c], down[r - 1][c]
        if r > 0:
            down[r][c] = [-10 ** 6] + [max(b[t], a[t - 1]) + x for t in range(1, k + 2)]
print(max(max(right[n - 1][m - 1]), max(down[n - 1][m - 1])))""")

# ---- 7회
from math import gcd
prob((7, 1), n="두 종소리", t="최대공약수와 최소공배수", f=lambda s: (lambda a, b, t: t // a + t // b - t // (a * b // gcd(a, b)))(*ints(s)), b=lambda s: (lambda a, b, t: sum(x % a == 0 or x % b == 0 for x in range(1, t + 1)))(*ints(s)), g=lambda: J((ri(1, 12), ri(1, 12), ri(1, 90))),
 v=lambda s: (lambda a, b, t: (1 <= a <= 10000 and 1 <= b <= 10000 and 1 <= t <= 10 ** 9, t <= 1000, b % a == 0, True))(*ints(s)),
 q="<p>학교에 종이 두 개 있어요. 파란 종은 <b>A분마다</b>, 노란 종은 <b>B분마다</b> 울려요. 그러니까 파란 종은 A분, 2 × A분, 3 × A분…에 울려요. 0분에는 울리지 않아요.</p><p>1분부터 T분까지 <b>종소리가 들리는 때</b>는 모두 몇 번인지 구하는 프로그램을 작성해 주세요. 두 종이 같은 때에 울리면 한 번으로 세요.</p>",
 i=["첫째 줄에 A, B, T가 공백으로 나뉘어 주어져요."], o="종소리가 들리는 때의 수를 출력해요.", lim=["1 ≤ A, B ≤ 10000", "1 ≤ T ≤ 1000000000", "주어지는 수는 모두 정수예요."],
 sub=[(25, "T ≤ 1000", lambda: ["1 1 1", "7 5 3", "6 4 1000", "9 9 100", "10 15 999", "100 30 1000"]), (25, "B는 A의 배수예요.", lambda: ["1 10000 1000000000", "3 12 1000000", "250 10000 999999999", "17 17 1000000000", "1 1 1000000000"]), (50, "추가 조건이 없어요.", lambda: ["6 4 1000000000", "9999 10000 1000000000", "7500 10000 999999999", "9973 9967 987654321", "10000 2 1000000000", "12 18 35", "8 12 1000000000"])],
 ex=[("4 6 20", "4, 6, 8, 12, 16, 18, 20분에 들려요. 12분에는 두 종이 함께 울려요."), ("3 9 10", "3, 6, 9분에 들려요.")],
 hint="파란 종이 울리는 횟수와 노란 종이 울리는 횟수를 더하면, 무엇을 두 번 세게 될까요?", sol="파란 종은 `T / A`번, 노란 종은 `T / B`번 울려요. 더하면 함께 울린 때를 두 번 센 것이니 한 번씩 빼야 해요.|함께 울리는 때는 A와 B의 <b>최소공배수</b>마다 와요. A × B마다가 아니에요. 4와 6은 24분이 아니라 12분에 처음 함께 울려요.|최소공배수는 A ÷ (최대공약수) × B예요. 최대공약수는 큰 수를 작은 수로 나눈 나머지를 되풀이해 구하는 유클리드 호제법으로 구해요. T가 10억이라 1분씩 세면 시간이 모자라요.",
 cpp="""int a, b, t;
cin >> a >> b >> t;
int x = a, y = b;
while (y > 0) {
    int r = x % y;
    x = y;
    y = r;
}
int both = a / x * b;
cout << t / a + t / b - t / both << endl;""",
 py="""a, b, t = map(int, input().split())
x, y = a, b
while y > 0:
    x, y = y, x % y
both = a // x * b
print(t // a + t // b - t // both)""")
def _f(s):      # 종류마다 마지막으로 나온 곳만 기억한다
    n, k, *a = ints(s); last = {}; st = best = 0
    for i, x in enumerate(a):
        last.pop(x, None); last[x] = i
        if len(last) > k: y = next(iter(last)); st = last.pop(y) + 1
        best = max(best, i - st + 1)
    return best
prob((7, 2), n="사탕 띠 자르기", t="투 포인터", f=_f, b=lambda s: (lambda n, k, *a: max(j - i for i in range(n) for j in range(i + 1, n + 1) if len(set(a[i:j])) <= k))(*ints(s)), g=lambda: f"{(n := ri(1, 10))} {ri(1, 4)}\n{J(arr(n, 1, 5))}",
 v=lambda s: (lambda n, k, *a: (1 <= n <= 20000 and 1 <= k <= 1000 and len(a) == n and 1 <= min(a) <= max(a) <= 1000, k == 1, n <= 200, True))(*ints(s)),
 q="<p>사탕 N개가 한 줄로 이어진 띠가 있어요. 사탕마다 맛을 나타내는 번호가 있어요. 띠에서 <b>이어진 한 부분</b>을 잘라 선물하려고 해요.</p><p>잘라 낸 부분에 든 맛이 <b>K가지 이하</b>여야 해요. 잘라 낼 수 있는 가장 긴 부분의 사탕 수를 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 사탕의 수 N과 K가 공백으로 나뉘어 주어져요.", "둘째 줄에 사탕의 맛 번호 N개가 왼쪽부터 공백으로 나뉘어 주어져요."], o="가장 긴 부분의 사탕 수를 출력해요.", lim=["1 ≤ N ≤ 20000", "1 ≤ K ≤ 1000", "1 ≤ 맛 번호 ≤ 1000", "주어지는 수는 모두 정수예요."],
 sub=[(20, "K = 1", lambda: ["1 1\n5", "6 1\n2 2 7 7 7 2", f"300 1\n{J(arr(300, 1, 2))}", f"20000 1\n{J([3] * 9000 + [4] * 11000)}"]), (30, "N ≤ 200", lambda: [f"{n} {k}\n{J(arr(n, 1, m))}" for n, k, m in ((8, 2, 4), (50, 3, 6), (200, 10, 20), (200, 30, 1000), (200, 1000, 1000))]), (50, "추가 조건이 없어요.", lambda: [f"{n} {k}\n{J(arr(n, 1, m))}" for n, k, m in ((20000, 5, 6), (20000, 300, 1000), (20000, 990, 1000), (19999, 40, 50))] + [f"20000 2\n{J([1, 2] * 5000 + arr(10000, 1, 9))}"])],
 ex=[("8 2\n1 2 1 3 3 1 2 2", "셋째부터 여섯째까지 1, 3, 3, 1을 자르면 두 가지 맛이에요."), ("4 3\n5 5 5 5", "모두 같은 맛이라 전부 자를 수 있어요.")],
 hint="오른쪽 끝을 한 칸 늘렸더니 맛이 너무 많아졌다면, 왼쪽 끝을 어디까지 줄이면 될까요?", sol="두 손가락으로 지금 자를 부분의 왼쪽 끝과 오른쪽 끝을 가리켜요. 맛마다 이 부분에 몇 개 있는지 `cnt`에 적고, 몇 가지 맛인지 `kind`에 적어요.|오른쪽 끝을 한 칸씩 늘려요. 새 맛이면 `kind`를 1 늘려요. `kind`가 K보다 커지면 K 이하가 될 때까지 <b>왼쪽 끝을 줄여요</b>. 어떤 맛이 0개가 되면 `kind`를 1 줄여요.|두 손가락은 모두 오른쪽으로만 가니 많아야 2 × N번 움직여요. 시작하는 곳마다 처음부터 다시 세면 N이 20000일 때 너무 느려요.",
 cpp="""int n, k;
cin >> n >> k;
vector<int> a(n), cnt(1001, 0);
for (int i = 0; i < n; i++) cin >> a[i];
int left = 0, kind = 0, best = 0;
for (int i = 0; i < n; i++) {
    if (cnt[a[i]] == 0) kind++;
    cnt[a[i]]++;
    while (kind > k) {
        cnt[a[left]]--;
        if (cnt[a[left]] == 0) kind--;
        left++;
    }
    best = max(best, i - left + 1);
}
cout << best << endl;""",
 py="""n, k = map(int, input().split())
a = list(map(int, input().split()))
cnt = [0] * 1001
left = kind = best = 0
for i in range(n):
    if cnt[a[i]] == 0:
        kind += 1
    cnt[a[i]] += 1
    while kind > k:
        cnt[a[left]] -= 1
        if cnt[a[left]] == 0:
            kind -= 1
        left += 1
    best = max(best, i - left + 1)
print(best)""")
def _f(s):      # 작은 무리를 큰 무리에 옮겨 적는다
    n, m, *a = ints(s); w = list(range(n + 1)); T = [[i] for i in range(n + 1)]
    for d, (x, y) in enumerate(_two(a), 1):
        x, y = w[x], w[y]
        if x == y: continue
        if len(T[x]) < len(T[y]): x, y = y, x
        for z in T[y]: w[z] = x
        T[x] += T[y]
        if len(T[x]) == n: return d
    return -1
def _b(s):
    n, m, *a = ints(s); e = _two(a)
    for d in range(1, m + 1):
        seen = {1}
        for _ in range(n): seen |= {y for x, y in e[:d] if x in seen} | {x for x, y in e[:d] if y in seen}
        if len(seen) == n: return d
    return -1
def _br(n, m, tree=True, near=0):      # 나무 모양 다리에 다른 다리를 섞는다
    e = [(ri(max(1, i - near) if near else 1, i - 1), i) for i in range(2, n + 1)] if tree else []
    while len(e) < m: e.append(tuple(R.sample(range(1, n + 1), 2)))
    e = [p if R.random() < .5 else p[::-1] for p in e]; R.shuffle(e); return f"{n} {len(e)}\n{rows(e)}"
prob((7, 3), n="섬을 잇는 다리", t="유니온 파인드", f=_f, b=_b, g=lambda: _br((n := ri(2, 6)), ri(1, 10), R.random() < .5),
 v=lambda s: (lambda n, m, *a: (2 <= n <= 3000 and 1 <= m <= 10000 and len(a) == 2 * m and all(1 <= x <= n and 1 <= y <= n and x != y for x, y in _two(a)), n <= 3, n <= 200 and m <= 200, True))(*ints(s)),
 q="<p>바다에 섬 N개가 있어요. 처음에는 섬을 잇는 다리가 하나도 없어요. 첫째 날부터 <b>하루에 하나씩</b> 두 섬을 잇는 다리를 놓아요. 다리는 양쪽으로 건널 수 있어요.</p><p><b>어느 섬에서 출발하든 다리만 건너 모든 섬에 갈 수 있게 되는 첫날</b>은 며칠째인지 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 섬의 수 N과 다리의 수 M이 공백으로 나뉘어 주어져요.", "다음 M줄에 다리를 놓는 차례대로 다리가 잇는 두 섬의 번호가 공백으로 나뉘어 주어져요. 같은 두 섬을 잇는 다리가 여러 번 나올 수 있어요."], o="모든 섬이 이어지는 첫날이 며칠째인지 출력해요. 다리를 모두 놓아도 이어지지 않으면 -1을 출력해요.", lim=["2 ≤ N ≤ 3000", "1 ≤ M ≤ 10000"],
 sub=[(15, "N ≤ 3", lambda: ["2 1\n2 1", "3 1\n1 3", "3 4\n1 2\n2 1\n1 2\n3 2", "3 2\n3 1\n2 3", "3 3\n2 3\n3 2\n2 3"]), (35, "N, M ≤ 200", lambda: [_br(6, 12), _br(100, 200), _br(200, 200), _br(60, 200, False), _br(200, 199, True, 2)]), (50, "추가 조건이 없어요.", lambda: [_br(3000, 10000), _br(3000, 9000, True, 3), _br(2000, 10000, False), _br(900, 10000, False), _br(3000, 2999, True, 1)])],
 ex=[("4 5\n1 2\n3 4\n2 1\n1 3\n2 4", "셋째 날까지는 (1, 2)와 (3, 4)가 따로 있어요. 넷째 날에 모두 이어져요."), ("3 1\n1 2", "3번 섬에는 갈 수 없어요.")],
 hint="처음에는 섬마다 따로 한 무리예요. 다리를 놓으면 무리의 수가 어떻게 바뀔까요?", sol="섬의 무리가 처음에는 N개예요. <b>서로 다른 무리</b>를 잇는 다리를 놓으면 무리가 하나 줄고, 같은 무리 안에 놓으면 그대로예요. 무리가 1개가 되는 날이 답이에요.|두 섬이 같은 무리인지 빨리 알려면 유니온 파인드를 써요. 섬마다 '위의 섬'을 적어 두고, 끝까지 따라가면 그 무리의 대장이 나와요. 대장이 다르면 한 대장 위에 다른 대장을 적어 두 무리를 합쳐요.|대장을 찾으면서 지나온 섬의 위를 바로잡아 두면 다음에 더 빨라요. 날마다 처음부터 탐색하면 다리가 많을 때 느려요.",
 top="""int up[3001];

int boss(int x) {
    while (up[x] != x) {
        up[x] = up[up[x]];
        x = up[x];
    }
    return x;
}
""",
 cpp="""int n, m, ans = -1;
cin >> n >> m;
for (int i = 1; i <= n; i++) up[i] = i;
int group = n;
for (int day = 1; day <= m; day++) {
    int a, b;
    cin >> a >> b;
    a = boss(a);
    b = boss(b);
    if (a != b) {
        up[a] = b;
        group--;
        if (group == 1) ans = day;
    }
}
cout << ans << endl;""",
 py="""n, m = map(int, input().split())
up = list(range(n + 1))

def boss(x):
    while up[x] != x:
        up[x] = up[up[x]]
        x = up[x]
    return x

group = n
ans = -1
for day in range(1, m + 1):
    a, b = map(int, input().split())
    a = boss(a)
    b = boss(b)
    if a != b:
        up[a] = b
        group -= 1
        if group == 1:
            ans = day
print(ans)""")
_nt = lambda s: (lambda n, m, *a: (a[:n], a[n:]))(*ints(s))
_sc = lambda x, y: 2 if x == y else 1 if abs(x - y) == 1 else 0
def _f(s):      # 뒤에서부터 채운다
    a, b = _nt(s); d = [0] * (len(b) + 1)
    for x in reversed(a):
        e = [0] * (len(b) + 1)
        for j in range(len(b) - 1, -1, -1): e[j] = max(e[j + 1], d[j], d[j + 1] + _sc(x, b[j]))
        d = e
    return d[0]
def _b(s):
    a, b = _nt(s); return max(sum(map(_sc, x, y)) for k in range(min(len(a), len(b)) + 1) for x in itertools.combinations(a, k) for y in itertools.combinations(b, k))
_sn = lambda n, m, c=(1, 2, 3, 4, 5, 6, 7): f"{n} {m}\n{J(R.choices(c, k=n))}\n{J(R.choices(c, k=m))}"
prob((7, 4), n="두 노래 닮은 점수", t="동적 계획법", f=_f, b=_b, g=lambda: _sn(ri(1, 5), ri(1, 5)),
 v=lambda s: (lambda a, b: (1 <= len(a) <= 300 and 1 <= len(b) <= 300 and len(a) == int(s.split()[0]) and len(b) == int(s.split()[1]) and set(a + b) <= set(range(1, 8)), len(a) == 1, set(a + b) <= {1, 7}, len(a) <= 8 and len(b) <= 8, True))(*_nt(s)),
 q="<p>노래 두 곡이 있어요. 첫째 곡은 음 N개, 둘째 곡은 음 M개로 되어 있고, 음은 1부터 7까지의 수예요.</p><p>첫째 곡의 음과 둘째 곡의 음을 하나씩 골라 <b>짝</b>을 지어요. 한 음은 한 번만 짝이 될 수 있고, <b>짝을 이은 선이 서로 엇갈리면 안 돼요</b>. 즉, 첫째 곡에서 더 뒤에 있는 음은 둘째 곡에서도 더 뒤에 있는 음과 짝이 되어야 해요. 짝이 없는 음이 있어도 돼요.</p><p>짝마다 두 음이 <b>같으면 2점</b>, <b>1만큼 다르면 1점</b>, 더 많이 다르면 0점이에요. 점수의 합의 최댓값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 N과 M이 공백으로 나뉘어 주어져요.", "둘째 줄에 첫째 곡의 음 N개가 공백으로 나뉘어 주어져요.", "셋째 줄에 둘째 곡의 음 M개가 공백으로 나뉘어 주어져요."], o="점수의 합의 최댓값을 출력해요.", lim=["1 ≤ N, M ≤ 300", "1 ≤ 음 ≤ 7", "주어지는 수는 모두 정수예요."],
 sub=[(10, "N = 1", lambda: ["1 1\n3\n3", "1 3\n4\n1 7 6", "1 5\n4\n1 5 7 3 2", _sn(1, 300)]), (25, "음은 모두 1 또는 7이에요.", lambda: [_sn(6, 5, (1, 7)), _sn(100, 80, (1, 7)), _sn(300, 300, (1, 7)), "3 3\n1 1 1\n7 7 7"]), (25, "N, M ≤ 8", lambda: [_sn(5, 6), _sn(8, 8), _sn(8, 7), _sn(8, 3)]), (40, "추가 조건이 없어요.", lambda: [_sn(40, 50), _sn(300, 300), _sn(300, 299), _sn(120, 300), _sn(300, 300, (1, 3, 5, 7))])],
 ex=[("4 3\n1 5 3 3\n1 3 4", "1과 1, 3과 3, 마지막 3과 4를 짝지으면 2 + 2 + 1 = 5점이에요."), ("2 2\n1 2\n6 7", "비슷한 음이 없어요.")],
 hint="두 곡의 마지막 음을 보세요. 두 음을 짝짓거나, 둘 중 하나를 쓰지 않거나 해요.", sol="`d[i][j]`를 첫째 곡의 앞 i개와 둘째 곡의 앞 j개만으로 얻는 가장 큰 점수라고 해요.|세 가지 방법이 있어요. 첫째 곡의 i번째 음을 쓰지 않으면 `d[i-1][j]`, 둘째 곡의 j번째 음을 쓰지 않으면 `d[i][j-1]`, 두 음을 짝지으면 `d[i-1][j-1]` + 두 음의 점수예요. 가장 큰 값을 적어요.|앞에서부터 비슷한 음이 나오는 대로 짝짓는 방법은 틀려요. 1점짜리 짝 때문에 뒤의 2점짜리 짝을 놓칠 수 있어요.",
 top="""int d[301][301];
""",
 cpp="""int n, m, a[301], b[301];
cin >> n >> m;
for (int i = 1; i <= n; i++) cin >> a[i];
for (int i = 1; i <= m; i++) cin >> b[i];
for (int i = 1; i <= n; i++)
    for (int j = 1; j <= m; j++) {
        int p = 0;
        if (a[i] == b[j]) p = 2;
        else if (abs(a[i] - b[j]) == 1) p = 1;
        d[i][j] = max(d[i - 1][j - 1] + p, max(d[i - 1][j], d[i][j - 1]));
    }
cout << d[n][m] << endl;""",
 py="""n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
point = [2, 1, 0, 0, 0, 0, 0]
d = [[0] * (m + 1) for _ in range(n + 1)]
for i in range(1, n + 1):
    for j in range(1, m + 1):
        p = point[abs(a[i - 1] - b[j - 1])]
        d[i][j] = max(d[i - 1][j - 1] + p, d[i - 1][j], d[i][j - 1])
print(d[n][m])""")

# ---- 8회
def _f(s):
    k, a, b = ints(s); p = [((x - 1) // k, (x - 1) % k if (x - 1) // k % 2 == 0 else k - 1 - (x - 1) % k) for x in (a, b)]; return abs(p[0][0] - p[1][0]) + abs(p[0][1] - p[1][1])
def _b(s):      # 한 칸씩 번호를 붙이며 간다
    k, a, b = ints(s); r = c = 0; w = 1; P_ = {}
    for x in range(1, max(a, b) + 1):
        P_[x] = r, c
        if 0 <= c + w < k: c += w
        else: r += 1; w = -w
    return abs(P_[a][0] - P_[b][0]) + abs(P_[a][1] - P_[b][1])
prob((8, 1), n="지그재그 사물함", t="몫과 나머지", f=_f, b=_b, g=lambda: J((ri(1, 7), ri(1, 40), ri(1, 40))),
 v=lambda s: (lambda k, a, b: (1 <= k <= 10000 and 1 <= a <= 10 ** 9 and 1 <= b <= 10 ** 9, a <= k and b <= k, a <= 1000 and b <= 1000, True))(*ints(s)),
 q="<p>사물함이 <b>한 줄에 K개씩</b> 놓여 있어요. 번호는 지그재그로 붙어 있어요. 첫째 줄은 왼쪽에서 오른쪽으로, 둘째 줄은 오른쪽에서 왼쪽으로, 셋째 줄은 다시 왼쪽에서 오른쪽으로 번호가 커져요. K가 4이면 이렇게 돼요.</p><table class=\"tb\"><tr><td>1</td><td>2</td><td>3</td><td>4</td></tr><tr><td>8</td><td>7</td><td>6</td><td>5</td></tr><tr><td>9</td><td>10</td><td>11</td><td>12</td></tr></table><p>한 번에 위, 아래, 왼쪽, 오른쪽으로 이웃한 사물함으로 한 칸씩 움직여요. A번 사물함에서 B번 사물함까지 가려면 적어도 몇 칸을 움직여야 하는지 구하는 프로그램을 작성해 주세요. 사물함은 끝없이 많아요.</p>",
 i=["첫째 줄에 K, A, B가 공백으로 나뉘어 주어져요."], o="움직이는 칸 수의 최솟값을 출력해요.", lim=["1 ≤ K ≤ 10000", "1 ≤ A, B ≤ 1000000000", "주어지는 수는 모두 정수예요."],
 sub=[(20, "A, B ≤ K", lambda: ["5 1 5", "10 7 3", "1 1 1", "10000 9999 2"]), (30, "A, B ≤ 1000", lambda: ["4 3 8", "7 100 23", "1 5 900", "13 1000 1", "10 500 501", "30 60 61", "999 1000 999"]), (50, "추가 조건이 없어요.", lambda: ["10000 1000000000 1", "9999 123456789 987654321", "1 1 1000000000", "2 999999999 1000000000", "777 500000000 500000777", "10000 10000 10001", "8 88888888 11111111"])],
 ex=[("4 3 8", "3번은 첫째 줄의 셋째 칸, 8번은 둘째 줄의 첫째 칸이에요. 아래로 1칸, 왼쪽으로 2칸 가요."), ("5 5 6", "6번은 5번 바로 아래에 있어요.")],
 hint="번호를 알면 몇째 줄의 몇째 칸인지 계산할 수 있어요. 번호에서 1을 빼고 K로 나누어 보세요.", sol="번호 x에서 1을 뺀 수를 K로 나눈 몫이 줄(0부터 셈)이고, 나머지가 그 줄에서 번호가 붙은 차례예요.|줄이 짝수이면 왼쪽부터 붙었으니 나머지가 그대로 칸이에요. 줄이 홀수이면 오른쪽부터 붙었으니 칸은 `K - 1 - 나머지`예요.|두 사물함의 줄과 칸을 구해 <b>줄의 차이와 칸의 차이</b>를 더해요. 1을 빼지 않으면 K의 배수인 번호에서 줄이 하나 밀려요.",
 cpp="""int k, a, b;
cin >> k >> a >> b;
a--;
b--;
int ra = a / k, rb = b / k, ca = a % k, cb = b % k;
if (ra % 2 == 1) ca = k - 1 - ca;
if (rb % 2 == 1) cb = k - 1 - cb;
cout << abs(ra - rb) + abs(ca - cb) << endl;""",
 py="""k, a, b = map(int, input().split())

def place(x):
    r = (x - 1) // k
    c = (x - 1) % k
    if r % 2 == 1:
        c = k - 1 - c
    return r, c

ra, ca = place(a)
rb, cb = place(b)
print(abs(ra - rb) + abs(ca - cb))""")
def _f(s):      # 뒤에서부터 건너뛰며 찾는다
    n, *a = ints(s); to = [n] * n; t = c = 0
    for i in range(n - 1, -1, -1):
        j = i + 1
        while j < n and a[j] <= a[i]: j = to[j]
        to[i] = j
        if j < n: t += j - i
        else: c += 1
    return f"{t} {c}"
def _b(s):
    n, *a = ints(s); d = [next((j - i for j in range(i + 1, n) if a[j] > a[i]), 0) for i in range(n)]; return f"{sum(d)} {d.count(0)}"
prob((8, 2), n="더 큰 나무 바라보기", t="스택", f=_f, b=_b, g=lambda: _ar(ri(1, 9), 1, 7),
 v=lambda s: (lambda n, *a: (1 <= n <= 20000 and len(a) == n and 1 <= min(a) <= max(a) <= 100000, n <= 3, n <= 500, True))(*ints(s)),
 q="<p>나무 N그루가 1미터 간격으로 한 줄로 서 있어요. 나무마다 <b>오른쪽</b>을 바라보며 자기보다 <b>키가 큰 첫 번째 나무</b>를 찾아요. 키가 같은 나무는 큰 나무가 아니에요.</p><p>찾은 나무까지의 거리를 모두 더한 값과, 더 큰 나무를 찾지 못한 나무의 수를 구하는 프로그램을 작성해 주세요. 바로 옆 나무까지의 거리는 1이에요.</p>",
 i=["첫째 줄에 나무의 수 N이 주어져요.", "둘째 줄에 나무의 키 N개가 왼쪽부터 공백으로 나뉘어 주어져요."], o="거리의 합과 찾지 못한 나무의 수를 공백으로 나누어 한 줄에 출력해요.", lim=["1 ≤ N ≤ 20000", "1 ≤ 나무의 키 ≤ 100000", "주어지는 수는 모두 정수예요."],
 sub=[(20, "N ≤ 3", lambda: ["1\n9", "2\n3 8", "3\n5 5 6", "3\n4 2 9", "3\n9 2 4"]), (30, "N ≤ 500", lambda: [_ar(7, 1, 10), _ar(100, 1, 1000), _ar(500, 1, 100000), _ar(500, 1, 3)]), (50, "추가 조건이 없어요.", lambda: [_ar(20000, 1, 100000), _ar(20000, 1, 40), f"20000\n{J(range(20000, 0, -1))}", f"20000\n{J(list(range(19999, 0, -1)) + [100000])}"])],
 ex=[("5\n3 1 2 5 4", "첫째 나무는 3미터, 둘째와 셋째 나무는 1미터 앞에서 찾아요. 5와 4는 찾지 못해요."), ("3\n7 7 7", "키가 같은 나무뿐이에요.")],
 hint="아직 더 큰 나무를 찾지 못한 나무들을 모아 두세요. 새 나무가 나타나면 누구의 답이 정해질까요?", sol="왼쪽부터 보면서 <b>아직 더 큰 나무를 찾지 못한 나무</b>를 스택에 쌓아요.|새 나무가 나오면 스택의 맨 위와 견줘요. 맨 위의 나무가 더 작으면 새 나무가 바로 그 나무의 답이에요. 거리를 더하고 꺼내요. 맨 위의 나무가 작지 않을 때까지 되풀이한 다음 새 나무를 쌓아요.|스택에는 아래에서 위로 키가 커지지 않게 쌓여 있어서 맨 위만 봐도 돼요. 나무마다 한 번 쌓고 한 번 꺼내니 빨라요. 끝까지 남은 나무는 찾지 못한 나무예요.",
 cpp="""int n;
cin >> n;
vector<int> a(n), st;
int sum = 0;
for (int i = 0; i < n; i++) {
    cin >> a[i];
    while (!st.empty() && a[st.back()] < a[i]) {
        sum += i - st.back();
        st.pop_back();
    }
    st.push_back(i);
}
cout << sum << " " << st.size() << endl;""",
 py="""n = int(input())
a = list(map(int, input().split()))
st = []
total = 0
for i in range(n):
    while st and a[st[-1]] < a[i]:
        total += i - st.pop()
    st.append(i)
print(total, len(st))""")
def _f(s):
    n, m, g = grid(s); w = bfs(g, at(g, "W"), lambda c: c not in "#E"); (a,), (e,) = at(g, "S"), at(g, "E"); d = {a: 0}; q = [a]
    for r, c in q:
        if (r, c) == e: return d[e]
        for x, y in D4:
            p = r + x, c + y
            if 0 <= p[0] < n and 0 <= p[1] < m and p not in d and g[p[0]][p[1]] != "#" and w.get(p, 10 ** 9) > d[r, c] + 1: d[p] = d[r, c] + 1; q.append(p)
    return -1
def _b(s):      # 1분씩 정말로 흘려 본다
    n, m, g = grid(s); near = lambda S_: {(r + x, c + y) for r, c in S_ for x, y in D4 if 0 <= r + x < n and 0 <= c + y < m and g[r + x][c + y] != "#"}; e = at(g, "E")[0]; w = set(at(g, "W")); me = set(at(g, "S")); t = 0
    while me and t <= n * m:
        if e in me: return t
        w |= near(w) - {e}; me = (me | near(me)) - w; t += 1
    return -1
def _tide(n, m, far):      # 구불구불한 길. 물은 far만큼 떨어진 곳에서 따라온다
    g = snake(n, m, ".", "E"); p = [(r, c) for r in range(n) for c in (range(m) if r % 4 == 0 else range(m - 1, -1, -1)) if g[r][c] != "#"]; g[0][0] = "W"; g[p[far][0]][p[far][1]] = "S"; return G(g)
prob((8, 3), n="밀물이 오기 전에", t="너비 우선 탐색", f=_f, b=_b, g=lambda: put(ri(1, 4), ri(3, 5), ".#W", "SEW", (7, 2, 1)),
 v=lambda s: (lambda n, m, g: (1 <= n <= 100 and 1 <= m <= 100 and len(g) == n and all(len(r) == m for r in g) and "".join(g).count("S") == 1 == "".join(g).count("E") and "W" in "".join(g) and set("".join(g)) <= set("SEW.#"), n == 1, "#" not in "".join(g), True))(*grid(s)),
 q="<p>세로 N칸, 가로 M칸인 갯벌에 게가 있어요. 밀물이 들어오기 전에 언덕으로 가야 해요.</p><ul><li><code>S</code>는 게가 처음 있는 칸, <code>E</code>는 언덕, <code>W</code>는 처음부터 물이 있는 칸이에요.</li><li><code>.</code>은 갯벌이고, <code>#</code>은 바위예요. 게도 물도 바위에는 갈 수 없어요.</li></ul><p>1분마다 이런 일이 차례대로 일어나요.</p><ul><li>먼저 물이 위, 아래, 왼쪽, 오른쪽의 이웃한 칸으로 <b>모두 번져요</b>. 언덕에는 물이 들어오지 않아요.</li><li>그다음 게가 위, 아래, 왼쪽, 오른쪽으로 한 칸 움직여요. <b>물이 있는 칸으로는 갈 수 없어요</b>. 물이 게가 있는 칸에 들어왔더라도, 그 1분 안에 물이 없는 칸으로 옮기면 괜찮아요.</li></ul><p>게가 언덕에 가는 데 걸리는 시간의 최솟값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 N과 M이 공백으로 나뉘어 주어져요.", "다음 N줄에 갯벌의 모습이 M글자씩 공백 없이 주어져요. S와 E는 하나씩 있고, W는 하나 이상 있어요."], o="걸리는 시간의 최솟값을 분 단위로 출력해요. 언덕에 갈 수 없으면 -1을 출력해요.", lim=["1 ≤ N, M ≤ 100"],
 sub=[(15, "N = 1", lambda: ["1 3\nSEW", "1 5\nWS..E", "1 5\nS.W.E", "1 6\nS...EW", "1 6\nW#S.#E", "1 100\n" + "W." + "S" + "." * 96 + "E", "1 5\nES#W."]), (25, "바위가 없어요.", lambda: [put(4, 5, ".", "SEW"), put(100, 100, ".", "SEW"), "3 5\nS...E\n.....\n..W..", "4 4\nS...\n....\n....\nW..E", put(100, 90, ".", "SEWWW")]), (60, "추가 조건이 없어요.", lambda: [put(6, 6, ".#", "SEW", (4, 1)), put(100, 100, ".#", "SEW", (4, 1)), put(100, 100, ".#", "SEW", (7, 2)), _tide(99, 100, 1), _tide(97, 60, 40), "3 5\nS....\n###..\nW...E", "4 5\nS.#.E\n..#..\n.....\nW...."])],
 ex=[("3 4\nS..E\n....\nW...", "물보다 먼저 윗줄을 지나 3분에 도착해요."), ("1 5\nS.W.E", "1분에 물이 양옆으로 번져 길이 막혀요.")],
 hint="칸마다 물이 들어오는 시각을 먼저 모두 구해 두면, 게를 움직일 때 견주기만 하면 돼요.", sol="너비 우선 탐색(BFS)을 두 번 해요. 첫 번째는 물이에요. 모든 W를 한꺼번에 큐에 넣고 칸마다 <b>물이 들어오는 시각</b>을 적어요.|두 번째는 게예요. 게가 어떤 칸에 t분에 가려면 그 칸에 물이 들어오는 시각이 <b>t보다 커야</b> 해요. 같은 시각이면 물이 먼저 들어오니 갈 수 없어요. 물이 아예 오지 않는 칸은 언제든 갈 수 있어요.|언덕에는 물이 들어오지 않으니, 물을 탐색할 때 E를 바위처럼 막아 둬요. 게가 제자리에서 기다리는 것은 도움이 되지 않아요.",
 cpp="""int n, m;
cin >> n >> m;
vector<string> g(n);
for (int i = 0; i < n; i++) cin >> g[i];
vector<vector<int> > w(n, vector<int>(m, 1000000)), d(n, vector<int>(m, -1));
queue<pair<int, int> > water, crab;
int er = 0, ec = 0;
for (int i = 0; i < n; i++)
    for (int j = 0; j < m; j++) {
        if (g[i][j] == 'W') {
            w[i][j] = 0;
            water.push(make_pair(i, j));
        }
        if (g[i][j] == 'S') {
            d[i][j] = 0;
            crab.push(make_pair(i, j));
        }
        if (g[i][j] == 'E') {
            er = i;
            ec = j;
        }
    }
int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};
while (!water.empty()) {
    int r = water.front().first, c = water.front().second;
    water.pop();
    for (int k = 0; k < 4; k++) {
        int nr = r + dr[k], nc = c + dc[k];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
        if (g[nr][nc] == '#' || g[nr][nc] == 'E' || w[nr][nc] != 1000000) continue;
        w[nr][nc] = w[r][c] + 1;
        water.push(make_pair(nr, nc));
    }
}
while (!crab.empty()) {
    int r = crab.front().first, c = crab.front().second;
    crab.pop();
    for (int k = 0; k < 4; k++) {
        int nr = r + dr[k], nc = c + dc[k];
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
        if (g[nr][nc] == '#' || d[nr][nc] != -1) continue;
        if (w[nr][nc] <= d[r][c] + 1) continue;
        d[nr][nc] = d[r][c] + 1;
        crab.push(make_pair(nr, nc));
    }
}
cout << d[er][ec] << endl;""",
 py="""from collections import deque

n, m = map(int, input().split())
g = [input() for _ in range(n)]
w = [[10 ** 6] * m for _ in range(n)]
d = [[-1] * m for _ in range(n)]
water = deque()
crab = deque()
for i in range(n):
    for j in range(m):
        if g[i][j] == "W":
            w[i][j] = 0
            water.append((i, j))
        if g[i][j] == "S":
            d[i][j] = 0
            crab.append((i, j))
        if g[i][j] == "E":
            er, ec = i, j
while water:
    r, c = water.popleft()
    for y, x in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
        if 0 <= y < n and 0 <= x < m and g[y][x] not in "#E" and w[y][x] == 10 ** 6:
            w[y][x] = w[r][c] + 1
            water.append((y, x))
while crab:
    r, c = crab.popleft()
    for y, x in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
        if 0 <= y < n and 0 <= x < m and g[y][x] != "#" and d[y][x] == -1 and w[y][x] > d[r][c] + 1:
            d[y][x] = d[r][c] + 1
            crab.append((y, x))
print(d[er][ec])""")
def _f(s):      # 고른 사람 수마다 만들 수 있는 합을 집합으로
    n, *a = ints(s); d = [{0}] + [set() for _ in range(n // 2)]
    for x in a:
        for k in range(n // 2, 0, -1): d[k] |= {y + x for y in d[k - 1]}
    return min(abs(sum(a) - 2 * y) for y in d[n // 2])
prob((8, 4), n="공평한 줄다리기", t="동적 계획법", f=_f, b=lambda s: (lambda n, *a: min(abs(sum(a) - 2 * sum(c)) for c in itertools.combinations(a, n // 2)))(*ints(s)), g=lambda: _ar(2 * ri(1, 5), 1, 20),
 v=lambda s: (lambda n, *a: (2 <= n <= 40 and n % 2 == 0 and len(a) == n and 1 <= min(a) <= max(a) <= 100, n == 2, max(a) <= 2, n <= 14, True))(*ints(s)),
 q="<p>N명이 두 편으로 나뉘어 줄다리기를 해요. N은 짝수이고, <b>두 편의 사람 수는 똑같아야</b> 해요. 사람마다 힘을 나타내는 수가 있어요.</p><p>한 편의 힘을 모두 더한 값과 다른 편의 힘을 모두 더한 값의 차이가 가장 작게 나누려고 해요. 그때의 차이를 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 사람의 수 N이 주어져요.", "둘째 줄에 사람마다의 힘 N개가 공백으로 나뉘어 주어져요."], o="두 편의 힘의 합의 차이의 최솟값을 출력해요.", lim=["2 ≤ N ≤ 40이고 N은 짝수예요.", "1 ≤ 힘 ≤ 100", "주어지는 수는 모두 정수예요."],
 sub=[(10, "N = 2", lambda: ["2\n5 9", "2\n7 7", "2\n100 1"]), (20, "힘은 모두 1 또는 2예요.", lambda: ["4\n1 2 2 2", "6\n1 1 1 1 2 2", _ar(40, 1, 2), _ar(38, 1, 2), f"40\n{J([1] * 39 + [2])}"]), (30, "N ≤ 14", lambda: [_ar(4, 1, 30), _ar(10, 1, 100), _ar(14, 1, 100), "14\n" + J([100, 90, 80] + [1] * 11), "6\n1 2 4 8 16 32"]), (40, "추가 조건이 없어요.", lambda: [_ar(40, 1, 100), f"40\n{J([2 * x for x in arr(39, 1, 50)] + [77])}", f"40\n{J([100] * 12 + arr(28, 1, 4))}", f"30\n{J([90, 95, 99, 100, 97, 96, 91] + [1] * 23)}", f"40\n{J([50] * 21 + [53] * 19)}"])],
 ex=[("4\n1 9 4 6", "1과 9, 4와 6으로 나누면 힘의 합이 10으로 같아요."), ("4\n1 1 1 9", "9가 있는 편에도 한 명이 더 있어야 해서 10과 2가 돼요.")],
 hint="한 편을 고르면 다른 편은 저절로 정해져요. '몇 명을 골라 힘의 합을 얼마로 만들 수 있는지'를 표에 적어 보세요.", sol="`can[k][s]`를 <b>k명을 골라 힘의 합을 s로</b> 만들 수 있는지라고 해요. 처음에는 `can[0][0]`만 참이에요.|사람을 한 명씩 보면서, 힘이 x인 사람을 넣으면 `can[k-1][s-x]`가 참일 때 `can[k][s]`도 참이 돼요. 같은 사람을 두 번 넣지 않으려면 k를 큰 수부터 봐요.|마지막에 `can[N/2][s]`가 참인 모든 s로 `전체 합 - 2 × s`의 절댓값을 구해 가장 작은 것을 골라요. 센 사람부터 번갈아 나누는 방법은 공평해 보이지만 늘 가장 좋지는 않아요. 파이썬에서는 표의 한 줄을 이진수 하나로 나타내면 아주 빨라요.",
 cpp="""int n, a[40], total = 0;
cin >> n;
for (int i = 0; i < n; i++) {
    cin >> a[i];
    total += a[i];
}
vector<vector<bool> > can(n / 2 + 1, vector<bool>(total + 1, false));
can[0][0] = true;
for (int i = 0; i < n; i++)
    for (int k = n / 2; k >= 1; k--)
        for (int s = a[i]; s <= total; s++)
            if (can[k - 1][s - a[i]]) can[k][s] = true;
int best = total;
for (int s = 0; s <= total; s++)
    if (can[n / 2][s]) best = min(best, abs(total - 2 * s));
cout << best << endl;""",
 py="""n = int(input())
a = list(map(int, input().split()))
total = sum(a)
# can[k]의 오른쪽에서 s번째 비트가 1이면 k명으로 합 s를 만들 수 있어요
can = [1] + [0] * (n // 2)
for x in a:
    for k in range(n // 2, 0, -1):
        can[k] |= can[k - 1] << x
best = total
for s in range(total + 1):
    if can[n // 2] >> s & 1:
        best = min(best, abs(total - 2 * s))
print(best)""")

# ---- 9회
def _f(s):      # 카드를 한 장씩 보며 1장, 2장, 3장 곱의 가장 큰 값과 작은 값을 고친다
    n, *a = ints(s); H, L = [1, None, None, None], [1, None, None, None]
    for x in a:
        for k in (3, 2, 1):
            if H[k - 1] is not None:
                p = H[k - 1] * x, L[k - 1] * x; H[k] = max(p if H[k] is None else (*p, H[k])); L[k] = min(p if L[k] is None else (*p, L[k]))
    return H[3]
prob((9, 1), n="카드 세 장의 곱", t="정렬과 경우 나누기", f=_f, b=lambda s: max(x * y * z for x, y, z in itertools.combinations(ints(s)[1:], 3)), g=lambda: _ar(ri(3, 8), -9, 9),
 v=lambda s: (lambda n, *a: (3 <= n <= 10000 and len(a) == n and -1000 <= min(a) <= max(a) <= 1000, n == 3, min(a) >= 0, True))(*ints(s)),
 q="<p>정수가 하나씩 적힌 카드가 N장 있어요. 0보다 작은 수가 적힌 카드도 있어요. 이 가운데 <b>서로 다른 카드 세 장</b>을 골라 적힌 수를 모두 곱해요.</p><p>곱의 최댓값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 카드의 수 N이 주어져요.", "둘째 줄에 카드에 적힌 수 N개가 공백으로 나뉘어 주어져요."], o="세 장의 곱의 최댓값을 출력해요.", lim=["3 ≤ N ≤ 10000", "−1000 ≤ 적힌 수 ≤ 1000", "주어지는 수는 모두 정수예요."],
 sub=[(20, "N = 3", lambda: ["3\n2 5 3", "3\n-2 5 3", "3\n-2 -5 3", "3\n-1000 -1000 -1000", "3\n0 -5 8"]), (30, "적힌 수는 모두 0 이상이에요.", lambda: [_ar(5, 0, 20), _ar(100, 0, 1000), _ar(10000, 0, 1000), "4\n0 0 9 9"]), (50, "추가 조건이 없어요.", lambda: ["4\n-10 -9 1 8", "5\n-5 -4 -3 -2 -1", "6\n-8 -7 5 6 7 1", "4\n-3 0 -2 -9", _ar(10000, -1000, 1000), _ar(10000, -1000, -5), _ar(200, -100, 60), _ar(200, -60, 100)])],
 ex=[("5\n-7 2 3 -4 1", "−7과 −4를 곱하면 28이고, 여기에 3을 곱하면 84예요."), ("3\n-1 5 2", "세 장뿐이라 모두 골라야 해요.")],
 hint="0보다 작은 수 두 개를 곱하면 0보다 큰 수가 돼요.", sol="카드를 정렬하면 후보는 두 가지뿐이에요. <b>가장 큰 세 장</b>을 고르거나, <b>가장 작은 두 장과 가장 큰 한 장</b>을 골라요.|0보다 작은 수는 두 장을 함께 골라야 곱이 커져요. 그때는 0에서 가장 먼 두 장, 곧 가장 작은 두 장이 좋아요.|모두 0보다 작을 때는 가장 큰 세 장이 답이에요. 두 후보 가운데 큰 쪽을 고르면 이런 때도 저절로 맞아요.",
 cpp="""int n;
cin >> n;
vector<int> a(n);
for (int i = 0; i < n; i++) cin >> a[i];
sort(a.begin(), a.end());
int x = a[n - 1] * a[n - 2] * a[n - 3];
int y = a[0] * a[1] * a[n - 1];
cout << max(x, y) << endl;""",
 py="""n = int(input())
a = sorted(map(int, input().split()))
x = a[-1] * a[-2] * a[-3]
y = a[0] * a[1] * a[-1]
print(max(x, y))""")
def _f(s):      # 시작이면 +1, 끝이면 -1. 0보다 큰 동안이 칠한 곳
    n, *a = ints(s); c = t = k = p = 0
    for x, w in sorted([(x, -1) for x in a[::2]] + [(y, 1) for y in a[1::2]]):
        if c: t += x - p
        elif w == -1: k += 1
        c -= w; p = x
    return f"{t} {k}"
def _b(s): n, *a = ints(s); c = sorted({i for x, y in _two(a) for i in range(x, y)}); return f"{len(c)} {sum(i - 1 not in c for i in c)}"
prob((9, 2), n="벽에 칠한 물감", t="정렬과 구간 합치기", f=_f, b=_b, g=lambda: _tb(ri(1, 6), 25, 6),
 v=lambda s: (lambda n, *a: (1 <= n <= 5000 and len(a) == 2 * n and all(0 <= x < y <= 10 ** 9 for x, y in _two(a)), n <= 2, max(a) <= 1000, True))(*ints(s)),
 q="<p>긴 벽에 물감을 N번 칠했어요. 한 번 칠할 때마다 왼쪽 끝에서 S인 곳부터 E인 곳까지 빈틈없이 칠했어요. 같은 곳을 여러 번 칠했을 수도 있어요.</p><p><b>물감이 칠해진 곳의 길이</b>를 모두 더한 값과, 칠해진 곳이 <b>몇 덩어리</b>인지 구하는 프로그램을 작성해 주세요. 겹친 곳의 길이는 한 번만 세고, 끝과 끝이 딱 맞닿은 곳은 이어진 한 덩어리로 봐요.</p>",
 i=["첫째 줄에 칠한 횟수 N이 주어져요.", "다음 N줄에 한 번 칠한 곳의 S와 E가 공백으로 나뉘어 주어져요."], o="칠해진 길이와 덩어리의 수를 공백으로 나누어 한 줄에 출력해요.", lim=["1 ≤ N ≤ 5000", "0 ≤ S < E ≤ 1000000000", "주어지는 수는 모두 정수예요."],
 sub=[(20, "N ≤ 2", lambda: ["1\n3 9", "2\n1 5\n5 8", "2\n4 9\n1 6", "2\n0 10\n3 4", "2\n7 9\n0 3"]), (30, "모든 수가 1000 이하예요.", lambda: [_tb(6, 60, 12), _tb(100, 1000, 8), _tb(5000, 1000, 2), _tb(150, 1000, 9)]), (50, "추가 조건이 없어요.", lambda: [_tb(50, 10 ** 9, 10 ** 7), _tb(5000, 10 ** 9, 10 ** 5), _tb(5000, 10 ** 9, 4 * 10 ** 5), _tb(5000, 20000, 5), "4\n0 1000000000\n5 7\n7 9\n8 10", "3\n0 100\n1 5\n50 120"])],
 ex=[("4\n1 4\n3 6\n8 9\n6 7", "1부터 7까지 이어진 한 덩어리와 8부터 9까지 한 덩어리예요. 길이는 6 + 1이에요."), ("2\n0 10\n2 5", "두 번째로 칠한 곳은 첫 번째 안에 들어 있어요.")],
 hint="왼쪽 끝이 작은 것부터 차례로 보면, 새로 칠한 곳은 지금 덩어리에 이어지거나 새 덩어리를 시작해요.", sol="칠한 곳을 S가 작은 것부터 정렬해요. 지금 덩어리가 어디까지 칠해졌는지 `end`에 기억해요.|다음 S가 `end`보다 크면 빈틈이 있으니 <b>새 덩어리</b>예요. 덩어리 수를 1 늘리고 길이에 E − S를 더해요. 그렇지 않으면 이어져 있으니, E가 `end`보다 클 때만 늘어난 만큼 E − `end`를 더해요.|E를 무조건 `end`로 바꾸면 안 돼요. 안쪽에 들어 있는 작은 것이 나오면 `end`가 오히려 줄어들어요.",
 cpp="""int n;
cin >> n;
vector<pair<int, int> > a(n);
for (int i = 0; i < n; i++) cin >> a[i].first >> a[i].second;
sort(a.begin(), a.end());
int end = -1, len = 0, cnt = 0;
for (int i = 0; i < n; i++) {
    int s = a[i].first, e = a[i].second;
    if (s > end) {
        cnt++;
        len += e - s;
        end = e;
    }
    else if (e > end) {
        len += e - end;
        end = e;
    }
}
cout << len << " " << cnt << endl;""",
 py="""n = int(input())
a = []
for _ in range(n):
    s, e = map(int, input().split())
    a.append((s, e))
a.sort()
end = -1
length = cnt = 0
for s, e in a:
    if s > end:
        cnt += 1
        length += e - s
        end = e
    elif e > end:
        length += e - end
        end = e
print(length, cnt)""")
def _lg(s): n, m, k, *g = s.split(); return int(n), int(m), int(k), g
def _f(s):      # 쓴 사다리 수가 적은 것부터가 아니라, 걸음마다 (칸, 사다리)를 모은다
    n, m, k, g = _lg(s); a, e = at(g, "S")[0], at(g, "E")[0]; now = {(*a, 0)}; seen = set(now); t = 0
    while now:
        if any(p[:2] == e for p in now): return t
        now = {(r + x, c + y, u + (g[r + x][c + y] == "#")) for r, c, u in now for x, y in D4 if 0 <= r + x < n and 0 <= c + y < m}; now = {p for p in now if p[2] <= k} - seen; seen |= now; t += 1
    return -1
def _b(s):      # 넘을 담을 미리 골라 빈칸으로 바꾼다
    n, m, k, g = _lg(s); W_ = at(g, "#"); best = []
    for c in itertools.combinations(W_, min(k, len(W_))):
        d = bfs([["." if (r, i) in c else x for i, x in enumerate(l)] for r, l in enumerate(g)], at(g, "S"), lambda x: x != "#").get(at(g, "E")[0])
        if d is not None: best.append(d)
    return min(best, default=-1)
def _wl(n, m, k, base=".#", w=(3, 1)): x = put(n, m, base, "SE", w).split("\n"); return "\n".join([x[0] + f" {k}"] + x[1:])
def _sk(n, m, k): x = G(snake(n, m, "S", "E")).split("\n"); return "\n".join([x[0] + f" {k}"] + x[1:])
prob((9, 3), n="사다리로 담 넘기", t="너비 우선 탐색", f=_f, b=_b, g=lambda: _wl(ri(1, 4), ri(2, 4), ri(0, 2), ".#", (3, 2)),
 v=lambda s: (lambda n, m, k, g: (1 <= n <= 50 and 1 <= m <= 50 and 0 <= k <= 5 and len(g) == n and all(len(r) == m for r in g) and "".join(g).count("S") == 1 == "".join(g).count("E") and set("".join(g)) <= set("SE.#"), n == 1, k == 0, True))(*_lg(s)),
 q="<p>세로 N칸, 가로 M칸인 마을에서 심부름을 가요. 한 번에 위, 아래, 왼쪽, 오른쪽으로 한 칸씩 움직여요.</p><ul><li><code>S</code>는 우리 집, <code>E</code>는 가게, <code>.</code>은 길이에요.</li><li><code>#</code>은 담이에요. 그냥은 갈 수 없지만, <b>사다리를 하나 쓰면</b> 담이 있는 칸으로 올라갈 수 있어요. 쓴 사다리는 다시 쓸 수 없어요.</li></ul><p>담이 있는 칸에서 이웃한 다른 담으로 가려면 사다리를 <b>또 하나</b> 써야 해요. 담에서 길로 내려올 때는 사다리가 필요 없어요. 사다리가 K개 있을 때, 가게까지 움직이는 횟수의 최솟값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 N, M, K가 공백으로 나뉘어 주어져요.", "다음 N줄에 마을의 모습이 M글자씩 공백 없이 주어져요."], o="움직이는 횟수의 최솟값을 출력해요. 가게에 갈 수 없으면 -1을 출력해요.", lim=["1 ≤ N, M ≤ 50", "0 ≤ K ≤ 5"],
 sub=[(15, "N = 1", lambda: ["1 2 0\nSE", "1 6 1\nS.##.E", "1 6 2\nE.##.S", "1 7 3\n#S#.#E#", "1 50 5\nS" + ".#" * 4 + "." * 40 + "E"]), (30, "K = 0", lambda: [_wl(4, 5, 0), _wl(50, 50, 0), _wl(50, 50, 0, ".#", (9, 5)), _sk(49, 50, 0), _wl(30, 50, 0, ".#", (5, 1))]), (55, "추가 조건이 없어요.", lambda: [_wl(5, 5, 1, ".#", (1, 1)), _wl(50, 50, 5, ".#", (1, 1)), _wl(50, 50, 3, ".#", (4, 5)), _sk(49, 50, 1), _sk(49, 50, 5), _wl(50, 50, 5, ".#", (1, 9)), "3 6 1\nS.#..E\n###.##\n....#."])],
 ex=[("3 4 1\nS#.E\n.#..\n.#..", "사다리를 써서 첫째 줄의 담을 바로 넘으면 3번이에요."), ("1 5 1\nS##.E", "담이 두 칸이라 사다리가 두 개 필요해요.")],
 hint="같은 칸에 왔더라도 남은 사다리의 수가 다르면 앞으로 갈 수 있는 곳이 달라요.", sol="너비 우선 탐색(BFS)을 하되, 다녀간 곳을 칸만으로 적지 않고 <b>(칸, 지금까지 쓴 사다리 수)</b>로 적어요. 사다리를 쓴 수마다 지도가 한 장씩 있다고 생각하면 돼요.|이웃한 칸이 길이면 같은 지도에서 움직이고, 담이면 쓴 수가 하나 많은 지도로 옮겨 가요. 쓴 수가 K를 넘으면 갈 수 없어요.|칸만으로 적으면, 사다리를 일찍 써서 빨리 온 길 때문에 사다리를 아껴서 온 길이 버려져요. 그러면 뒤에 있는 담을 넘지 못해 틀려요.",
 top="""int d[50][50][6];
""",
 cpp="""int n, m, k;
cin >> n >> m >> k;
vector<string> g(n);
queue<int> q;
for (int i = 0; i < n; i++) {
    cin >> g[i];
    for (int j = 0; j < m; j++) {
        for (int u = 0; u <= k; u++) d[i][j][u] = -1;
        if (g[i][j] == 'S') {
            d[i][j][0] = 0;
            q.push(i);
            q.push(j);
            q.push(0);
        }
    }
}
int dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1}, ans = -1;
while (!q.empty()) {
    int r = q.front();
    q.pop();
    int c = q.front();
    q.pop();
    int u = q.front();
    q.pop();
    if (g[r][c] == 'E') {
        ans = d[r][c][u];
        break;
    }
    for (int i = 0; i < 4; i++) {
        int nr = r + dr[i], nc = c + dc[i], nu = u;
        if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
        if (g[nr][nc] == '#') nu++;
        if (nu > k || d[nr][nc][nu] != -1) continue;
        d[nr][nc][nu] = d[r][c][u] + 1;
        q.push(nr);
        q.push(nc);
        q.push(nu);
    }
}
cout << ans << endl;""",
 py="""from collections import deque

n, m, k = map(int, input().split())
g = [input() for _ in range(n)]
d = [[[-1] * (k + 1) for _ in range(m)] for _ in range(n)]
q = deque()
for i in range(n):
    if "S" in g[i]:
        j = g[i].index("S")
        d[i][j][0] = 0
        q.append((i, j, 0))
ans = -1
while q:
    r, c, u = q.popleft()
    if g[r][c] == "E":
        ans = d[r][c][u]
        break
    for y, x in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
        if 0 <= y < n and 0 <= x < m:
            w = u + (g[y][x] == "#")
            if w <= k and d[y][x][w] == -1:
                d[y][x][w] = d[r][c][u] + 1
                q.append((y, x, w))
print(ans)""")
def _vg(s): n, m, *a = ints(s); return n, a[:n], [tuple(a[i:i + 3]) for i in range(n, n + 3 * m, 3)]
def _f(s):      # 더 줄어들지 않을 때까지 모든 길로 고친다
    n, w, e = _vg(s); d = [10 ** 9] * (n + 1); d[1] = 0; w = [0, 0] + w[1:]; ch = True
    while ch:
        ch = False
        for a, b, t in e:
            for x, y in ((a, b), (b, a)):
                if d[x] + w[x] + t < d[y]: d[y] = d[x] + w[x] + t; ch = True
    return d[n]
def _b(s):
    n, w, e = _vg(s); best = [10 ** 9]
    def go(x, seen, t):
        if x == n: best[0] = min(best[0], t); return
        for a, b, c in e:
            for p, y in ((a, b), (b, a)):
                if p == x and y not in seen: go(y, seen | {y}, t + c + (w[x - 1] if x != 1 else 0))
    go(1, {1}, 0); return best[0]
def _vl(n, m, w, t, near=6):
    e = {(ri(max(1, i - near), i - 1), i) for i in range(2, n + 1)}
    while len(e) < min(m, n * (n - 1) // 2): a = ri(1, n - 1); e.add((a, ri(a + 1, min(n, a + near)) if n > 12 else ri(a + 1, n)))
    e = [(*(p if R.random() < .5 else p[::-1]), ri(1, t)) for p in sorted(e)]; R.shuffle(e); return f"{n} {len(e)}\n{J(arr(n, 0, w))}\n{rows(e)}"
prob((9, 4), n="쉬어 가는 마을", t="다익스트라", f=_f, b=_b, g=lambda: _vl(ri(2, 6), ri(1, 9), 9, 9),
 v=lambda s: (lambda n, w, e: (2 <= n <= 1000 and 1 <= len(e) <= 5000 and len(w) == n and all(0 <= x <= 1000 for x in w) and all(1 <= a <= n and 1 <= b <= n and a != b and 1 <= t <= 1000 for a, b, t in e) and len({tuple(sorted(p[:2])) for p in e}) == len(e) and _f0v(s) < 10 ** 9, n == 3, max(w) == 0 and all(t == 1 for _, _, t in e), True))(*_vg(s)),
 q="<p>마을 N개와 두 마을을 잇는 길 M개가 있어요. 길은 양쪽으로 다닐 수 있고, 길마다 지나는 데 걸리는 시간이 있어요. 할머니가 <b>1번 마을에서 N번 마을까지</b> 걸어가요.</p><p>할머니는 가는 도중에 지나는 마을마다 <b>반드시 쉬어요</b>. i번 마을에서는 R<sub>i</sub>분 동안 쉬어요. 출발하는 1번 마을과 도착하는 N번 마을에서는 쉬지 않아요.</p><p>N번 마을에 도착할 때까지 걸리는 시간의 최솟값을 구하는 프로그램을 작성해 주세요. 언제나 갈 수 있는 길이 있어요.</p>",
 i=["첫째 줄에 마을의 수 N과 길의 수 M이 공백으로 나뉘어 주어져요.", "둘째 줄에 R₁부터 Rₙ까지 N개의 수가 공백으로 나뉘어 주어져요.", "다음 M줄에 길 하나가 잇는 두 마을의 번호와 걸리는 시간 T가 공백으로 나뉘어 주어져요. 같은 두 마을을 잇는 길은 하나뿐이에요."], o="걸리는 시간의 최솟값을 분 단위로 출력해요.", lim=["2 ≤ N ≤ 1000", "1 ≤ M ≤ 5000", "0 ≤ R ≤ 1000", "1 ≤ T ≤ 1000", "주어지는 수는 모두 정수예요."],
 sub=[(15, "N = 3", lambda: ["3 3\n9 4 9\n1 2 3\n2 3 3\n1 3 11", "3 2\n1 1 1\n2 1 5\n3 2 6", "3 3\n0 100 0\n1 2 1\n2 3 1\n3 1 90", "3 3\n5 0 5\n1 2 4\n3 2 4\n1 3 8"]), (30, "R은 모두 0이고 T는 모두 1이에요.", lambda: [_vl(6, 8, 0, 1), _vl(1000, 5000, 0, 1), _vl(1000, 1500, 0, 1, 3), _vl(800, 799, 0, 1)]), (55, "추가 조건이 없어요.", lambda: [_vl(7, 12, 20, 20), _vl(300, 900, 1000, 1000), _vl(1000, 5000, 1000, 1000), _vl(1000, 5000, 1000, 20, 40), _vl(1000, 5000, 5, 1000, 300)])],
 ex=[("4 4\n0 5 1 0\n1 2 1\n2 4 1\n1 3 3\n3 4 2", "2번 마을로 가면 1 + 5 + 1 = 7분, 3번 마을로 가면 3 + 1 + 2 = 6분이에요."), ("3 3\n9 4 9\n1 2 1\n2 3 1\n1 3 8", "바로 가면 8분이지만, 2번 마을에서 쉬어 가도 1 + 4 + 1 = 6분이에요.")],
 hint="어떤 마을에서 다음 마을로 떠날 때, 쉬는 시간을 길의 시간에 미리 더해서 생각해 보세요.", sol="x번 마을에서 y번 마을로 가는 데 드는 시간을 <b>R<sub>x</sub> + T</b>라고 보면, 쉬는 시간이 없는 가장 짧은 길 문제가 돼요. 1번 마을에서는 쉬지 않으니 R₁을 0으로 바꿔요.|길마다 시간이 달라서 너비 우선 탐색으로는 안 되고, 다익스트라를 써요. 아직 정해지지 않은 마을 가운데 가장 빨리 도착하는 마을을 골라 시간을 정하고, 그 마을에서 갈 수 있는 이웃의 시간을 고쳐요.|N이 1000이라서 가장 빠른 마을을 매번 훑어서 찾아도 되고, 우선순위 큐를 쓰면 더 빨라요. N번 마을에서는 다시 떠나지 않으니 Rₙ은 저절로 들어가지 않아요.",
 cpp="""int n, m;
cin >> n >> m;
vector<int> rest(n + 1), d(n + 1, 1000000000);
vector<bool> done(n + 1, false);
vector<vector<pair<int, int> > > f(n + 1);
for (int i = 1; i <= n; i++) cin >> rest[i];
rest[1] = 0;
for (int i = 0; i < m; i++) {
    int a, b, t;
    cin >> a >> b >> t;
    f[a].push_back(make_pair(b, t));
    f[b].push_back(make_pair(a, t));
}
d[1] = 0;
for (int step = 0; step < n; step++) {
    int x = 0;
    for (int i = 1; i <= n; i++)
        if (!done[i] && (x == 0 || d[i] < d[x])) x = i;
    if (d[x] == 1000000000) break;
    done[x] = true;
    for (int i = 0; i < (int)f[x].size(); i++) {
        int y = f[x][i].first, t = f[x][i].second;
        d[y] = min(d[y], d[x] + rest[x] + t);
    }
}
cout << d[n] << endl;""",
 py="""import heapq

n, m = map(int, input().split())
rest = [0] + list(map(int, input().split()))
rest[1] = 0
f = [[] for _ in range(n + 1)]
for _ in range(m):
    a, b, t = map(int, input().split())
    f[a].append((b, t))
    f[b].append((a, t))
d = [10 ** 9] * (n + 1)
d[1] = 0
q = [(0, 1)]
while q:
    now, x = heapq.heappop(q)
    if now > d[x]:
        continue
    for y, t in f[x]:
        if now + rest[x] + t < d[y]:
            d[y] = now + rest[x] + t
            heapq.heappush(q, (d[y], y))
print(d[n])""")
_f0v = _f

# ---- 10회
def _f(s):      # 가장 긴 막대를 정하면 그다음으로 긴 두 개가 가장 좋다
    n, *a = ints(s); a.sort(); return max((sum(a[i - 2:i + 1]) for i in range(2, n) if a[i - 2] + a[i - 1] > a[i]), default=-1)
def _fib(n, m):
    a = [1, 1]
    while len(a) < n and a[-1] + a[-2] <= m: a.append(a[-1] + a[-2])
    R.shuffle(a); return f"{len(a)}\n{J(a)}"
prob((10, 1), n="가장 큰 삼각형", t="정렬", f=_f, b=lambda s: max((x + y + z for x, y, z in map(sorted, itertools.combinations(ints(s)[1:], 3)) if x + y > z), default=-1), g=lambda: _ar(ri(3, 7), 1, 30),
 v=lambda s: (lambda n, *a: (3 <= n <= 10000 and len(a) == n and 1 <= min(a) <= max(a) <= 100000, n == 3, n <= 50, True))(*ints(s)),
 q="<p>길이가 여러 가지인 막대가 N개 있어요. 이 가운데 <b>막대 세 개</b>를 골라 끝과 끝을 이어 삼각형을 만들어요. 막대를 자르거나 이어 붙일 수는 없어요.</p><p>세 막대로 삼각형을 만들려면 <b>가장 긴 막대가 나머지 두 막대의 길이의 합보다 짧아야</b> 해요. 만들 수 있는 삼각형의 둘레의 최댓값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 막대의 수 N이 주어져요.", "둘째 줄에 막대의 길이 N개가 공백으로 나뉘어 주어져요."], o="둘레의 최댓값을 출력해요. 삼각형을 하나도 만들 수 없으면 -1을 출력해요.", lim=["3 ≤ N ≤ 10000", "1 ≤ 막대의 길이 ≤ 100000", "주어지는 수는 모두 정수예요."],
 sub=[(20, "N = 3", lambda: ["3\n3 4 5", "3\n9 2 3", "3\n7 7 7", "3\n10 4 6", "3\n1 100000 100000"]), (30, "N ≤ 50", lambda: [_ar(5, 1, 60), _ar(50, 1, 1000), _fib(24, 100000), "6\n1 2 4 8 16 31", "7\n50000 2 2 3 100000 700 20000"]), (50, "추가 조건이 없어요.", lambda: [_ar(10000, 1, 100000), f"10000\n{J([100000, 60000, 30000, 14000] + arr(9996, 1, 6000))}", f"9999\n{J([90000, 40000] + [1] * 9997)}", _ar(300, 1, 100000)])],
 ex=[("5\n2 3 9 4 5", "9는 4 + 5와 같아서 삼각형이 되지 않아요. 5, 4, 3으로 만들면 둘레가 12예요."), ("3\n1 2 3", "1 + 2가 3보다 길지 않아요.")],
 hint="가장 긴 막대를 하나 정했다면, 나머지 두 막대는 어떤 것을 고르는 것이 가장 좋을까요?", sol="막대를 긴 것부터 정렬해요. 가장 긴 막대를 정했으면 나머지 두 개는 <b>바로 다음으로 긴 두 개</b>가 가장 좋아요. 두 막대가 길수록 삼각형이 되기도 쉽고 둘레도 길어요.|그래서 정렬한 줄에서 이웃한 세 개만 보면 돼요. 긴 쪽부터 보다가 삼각형이 되는 세 개를 처음 만나면 그것이 답이에요.|세 개를 고르는 모든 방법을 보면 N이 50일 때까지는 괜찮지만, 10000이면 너무 많아요.",
 cpp="""int n, ans = -1;
cin >> n;
vector<int> a(n);
for (int i = 0; i < n; i++) cin >> a[i];
sort(a.begin(), a.end());
for (int i = n - 1; i >= 2; i--)
    if (a[i - 2] + a[i - 1] > a[i]) {
        ans = a[i - 2] + a[i - 1] + a[i];
        break;
    }
cout << ans << endl;""",
 py="""n = int(input())
a = sorted(map(int, input().split()))
ans = -1
for i in range(n - 1, 1, -1):
    if a[i - 2] + a[i - 1] > a[i]:
        ans = a[i - 2] + a[i - 1] + a[i]
        break
print(ans)""")
_mvs = {"U": (0, 1), "D": (0, -1), "L": (-1, 0), "R": (1, 0)}
def _f(s):      # 가로와 세로를 돌려 본 두 방향(x + y, x - y)에서 가장 먼 값을 구한다
    n, k, t = s.split(); k = int(k); best = 0; end = []
    for u, w in ((1, 1), (1, -1)):
        p = list(itertools.accumulate(_mvs[c][0] * u + _mvs[c][1] * w for c in t)); D_ = p[-1]; end.append(abs(D_ * k)); hi, lo = max(p), min(p); best = max(best, hi + max(0, D_ * (k - 1)), -(lo + min(0, D_ * (k - 1))))
    return f"{max(end)} {best}"
def _b(s):
    n, k, t = s.split(); x = y = best = 0
    for c in t * int(k): x += _mvs[c][0]; y += _mvs[c][1]; best = max(best, abs(x) + abs(y))
    return f"{abs(x) + abs(y)} {best}"
_cm = lambda n, k, c="UDLR": f"{n} {k}\n{''.join(R.choices(c, k=n))}"
def _loop(n, k): a = R.choices("UDLR", k=n // 2); a += ["UDLR"["DURL".index(c)] for c in a]; R.shuffle(a); return f"{len(a)} {k}\n{''.join(a)}"
prob((10, 2), n="되풀이하는 로봇", t="규칙 찾기", f=_f, b=_b, g=lambda: _cm(ri(1, 6), ri(1, 5)),
 v=lambda s: (lambda n, k, t: (1 <= int(n) <= 1000 and 1 <= int(k) <= 10 ** 6 and len(t) == int(n) and set(t) <= set("UDLR"), k == "1", t.count("U") == t.count("D") and t.count("L") == t.count("R"), int(n) * int(k) <= 100000, True))(*s.split()),
 q="<p>끝없이 넓은 모눈 바닥에 로봇이 있어요. 로봇은 명령 N개를 차례대로 따라 한 칸씩 움직여요. <code>U</code>는 위, <code>D</code>는 아래, <code>L</code>은 왼쪽, <code>R</code>은 오른쪽이에요.</p><p>명령을 끝까지 따라 하면 다시 첫 명령부터 시작해, 모두 <b>K번 되풀이</b>해요. 어떤 칸까지의 <b>거리</b>는 출발한 칸에서 가로로 떨어진 칸 수와 세로로 떨어진 칸 수를 더한 값이에요.</p><p>모든 명령이 끝났을 때 로봇이 있는 칸까지의 거리와, 움직이는 동안 <b>가장 멀리 갔을 때</b>의 거리를 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 명령의 수 N과 되풀이하는 횟수 K가 공백으로 나뉘어 주어져요.", "둘째 줄에 명령 N개가 공백 없이 주어져요."], o="마지막 거리와 가장 멀리 갔을 때의 거리를 공백으로 나누어 한 줄에 출력해요.", lim=["1 ≤ N ≤ 1000", "1 ≤ K ≤ 1000000"],
 sub=[(20, "K = 1", lambda: ["1 1\nU", "6 1\nRRULLD", _cm(100, 1), _cm(1000, 1), _cm(1000, 1, "UURL")]), (20, "명령을 한 번 끝까지 따라 하면 출발한 칸으로 돌아와요.", lambda: ["4 1000000\nURDL", _loop(20, 1000), _loop(1000, 1000000), "8 77\nUUURDDDL"]), (20, "N × K ≤ 100000", lambda: [_cm(5, 9), _cm(1000, 100), _cm(10, 10000, "UUDR"), "6 30\nLLLRRU"]), (40, "추가 조건이 없어요.", lambda: [_cm(1000, 1000000), _cm(999, 999999, "LLDR"), "1 1000000\nD", "1000 1000000\n" + "R" * 1000, "9 1000000\nUUUUDDDDL", _cm(37, 987654), "1000 1000000\n" + "L" * 499 + "R" * 500 + "U"])],
 ex=[("3 2\nRUL", "한 번 따라 하면 위로 한 칸 간 셈이에요. 두 번째에 오른쪽, 위로 갔을 때가 3으로 가장 멀어요."), ("4 5\nRRLL", "늘 출발한 칸으로 돌아와요. 가장 멀 때는 2예요.")],
 hint="한 번 되풀이할 때마다 로봇은 똑같은 만큼 옮겨져요. 가장 멀리 가는 것은 몇 번째 되풀이 때일까요?", sol="명령을 한 번 끝까지 따라 하면 (dx, dy)만큼 옮겨진다고 해요. 그러면 마지막 자리는 (dx × K, dy × K)예요.|i번째 명령까지 따라 한 자리는 되풀이할 때마다 (dx, dy)씩 <b>한쪽으로만</b> 밀려요. 한쪽으로 곧게 가는 점은 처음이나 마지막에 가장 멀어요. 그러니 가장 먼 때는 <b>첫 번째 되풀이나 마지막 되풀이</b> 안에 있어요.|첫 번째는 그대로 따라가고, 마지막은 (dx × (K − 1), dy × (K − 1))에서 시작해 따라가면 돼요. 마지막 되풀이만 보면 K가 작을 때 첫 번째에서 더 멀리 간 것을 놓칠 수 있어요.",
 cpp="""int n, k;
string s;
cin >> n >> k >> s;
int x = 0, y = 0, best = 0;
for (int turn = 0; turn < 2; turn++) {
    for (int i = 0; i < n; i++) {
        if (s[i] == 'U') y++;
        if (s[i] == 'D') y--;
        if (s[i] == 'L') x--;
        if (s[i] == 'R') x++;
        best = max(best, abs(x) + abs(y));
    }
    if (turn == 0) {
        x *= k - 1;
        y *= k - 1;
    }
}
int last = abs(x) + abs(y);
cout << last << " " << best << endl;""",
 py="""n, k = map(int, input().split())
s = input()
x = y = best = 0
for turn in range(2):
    for c in s:
        if c == "U":
            y += 1
        elif c == "D":
            y -= 1
        elif c == "L":
            x -= 1
        else:
            x += 1
        best = max(best, abs(x) + abs(y))
    if turn == 0:
        x *= k - 1
        y *= k - 1
print(abs(x) + abs(y), best)""")
def _f(s):      # 사람마다 두 자리를 만들어 합친다
    n, m, *a = ints(s); p = list(range(2 * n + 2))
    def find(x):
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    for x, y in _two(a): p[find(2 * x)] = find(2 * y + 1); p[find(2 * x + 1)] = find(2 * y)
    if any(find(2 * i) == find(2 * i + 1) for i in range(1, n + 1)): return -1
    c = {}
    for i in range(1, n + 1):
        u, v = find(2 * i), find(2 * i + 1); k = min(u, v), max(u, v); c.setdefault(k, [0, 0])[u > v] += 1
    return sum(map(max, c.values()))
def _b(s): n, m, *a = ints(s); return max((sum(t) for t in itertools.product((0, 1), repeat=n) if all(t[x - 1] != t[y - 1] for x, y in _two(a))), default=-1)
def _an(n, m, parts=1, odd=0):      # 무리마다 두 편으로 갈라 다른 편끼리만 잇는다
    e = set(); p = list(range(1, n + 1)); R.shuffle(p); side = [R.random() < .35 for _ in p]; t = 0
    while len(e) < m and t < 50 * m:
        t += 1; i, j = R.sample(range(n), 2)
        if i % parts == j % parts and side[i] != side[j]: e.add((min(p[i], p[j]), max(p[i], p[j])))
    if odd:
        i, j, k = [x for x in range(n) if x % parts == 0][:3]
        for x, y in ((i, j), (j, k), (i, k)): e.add((min(p[x], p[y]), max(p[x], p[y])))
    e = [x if R.random() < .5 else x[::-1] for x in sorted(e)]; R.shuffle(e); return f"{n} {len(e)}\n{rows(e)}"
prob((10, 3), n="사이좋은 우리 나누기", t="그래프 탐색", f=_f, b=_b, g=lambda: (lambda n: (lambda e: f"{n} {len(e)}\n{rows(e)}")(_ed(n, ri(1, 6), False)))(ri(2, 7)),
 v=lambda s: (lambda n, m, *a: (2 <= n <= 2000 and 1 <= m <= 10000 and len(a) == 2 * m and all(1 <= x <= n and 1 <= y <= n and x != y for x, y in _two(a)) and len({tuple(sorted(p)) for p in _two(a)}) == m, m == 1, n <= 15, True))(*ints(s)),
 q="<p>동물원에 동물 N마리가 있고, 사이가 나쁜 두 마리가 M쌍 있어요. 동물들을 <b>햇살 우리</b>와 <b>그늘 우리</b>에 나누어 넣어요. <b>사이가 나쁜 두 마리를 같은 우리에 넣으면 안 돼요</b>.</p><p>햇살 우리가 더 넓어서, 햇살 우리에 되도록 많은 동물을 넣으려고 해요. 한 우리가 비어 있어도 돼요. 햇살 우리에 넣을 수 있는 동물 수의 최댓값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 동물의 수 N과 사이가 나쁜 쌍의 수 M이 공백으로 나뉘어 주어져요.", "다음 M줄에 사이가 나쁜 두 동물의 번호가 공백으로 나뉘어 주어져요. 같은 쌍은 한 번만 나와요."], o="햇살 우리에 넣을 수 있는 동물 수의 최댓값을 출력해요. 약속을 지켜 나눌 수 없으면 -1을 출력해요.", lim=["2 ≤ N ≤ 2000", "1 ≤ M ≤ 10000"],
 sub=[(10, "M = 1", lambda: ["2 1\n1 2", "7 1\n3 6", "2000 1\n1999 4"]), (35, "N ≤ 15", lambda: [_an(6, 5), _an(15, 12, 2), _an(15, 14, 1), _an(12, 9, 2, 1), "5 5\n1 2\n2 3\n3 4\n4 5\n5 1", "6 6\n1 2\n2 3\n3 4\n4 5\n5 6\n6 1"]), (55, "추가 조건이 없어요.", lambda: [_an(2000, 10000), _an(2000, 5000, 40), _an(2000, 1500, 7), _an(2000, 9000, 5, 1), f"2000 1999\n{rows((i, i + 1) for i in range(1, 2000))}"])],
 ex=[("5 3\n1 2\n2 3\n4 5", "햇살 우리에 1, 3과 4를 넣고 그늘 우리에 2와 5를 넣어요."), ("3 3\n1 2\n2 3\n1 3", "세 마리가 모두 서로 사이가 나빠서 두 우리로 나눌 수 없어요.")],
 hint="한 마리의 우리를 정하면, 사이가 나쁜 동물들의 우리도 차례로 모두 정해져요.", sol="동물을 점으로, 사이가 나쁜 쌍을 선으로 그려요. 한 마리를 0번 편으로 정하면 이웃은 1번 편, 그 이웃은 다시 0번 편이에요. 너비 우선 탐색(BFS)으로 퍼져 나가며 정해요. 이웃이 벌써 <b>같은 편</b>이면 나눌 수 없으니 −1이에요.|선으로 이어지지 않은 무리는 서로 아무 상관이 없어요. 그러니 <b>무리마다 따로</b> 0번 편과 1번 편 가운데 많은 쪽을 햇살 우리에 넣어요.|모든 동물을 한꺼번에 세어 많은 편을 고르면 틀려요. 무리마다 많은 쪽을 더해야 해요. 싸우지 않는 동물은 혼자서 한 무리예요.",
 cpp="""int n, m, ans = 0;
cin >> n >> m;
vector<vector<int> > f(n + 1);
vector<int> side(n + 1, -1);
for (int i = 0; i < m; i++) {
    int a, b;
    cin >> a >> b;
    f[a].push_back(b);
    f[b].push_back(a);
}
bool ok = true;
for (int s = 1; s <= n; s++) {
    if (side[s] != -1) continue;
    int cnt[2] = {0, 0};
    queue<int> q;
    side[s] = 0;
    q.push(s);
    while (!q.empty()) {
        int x = q.front();
        q.pop();
        cnt[side[x]]++;
        for (int i = 0; i < (int)f[x].size(); i++) {
            int y = f[x][i];
            if (side[y] == -1) {
                side[y] = 1 - side[x];
                q.push(y);
            }
            else if (side[y] == side[x]) ok = false;
        }
    }
    ans += max(cnt[0], cnt[1]);
}
if (ok) cout << ans << endl;
else cout << -1 << endl;""",
 py="""from collections import deque

n, m = map(int, input().split())
f = [[] for _ in range(n + 1)]
for _ in range(m):
    a, b = map(int, input().split())
    f[a].append(b)
    f[b].append(a)
side = [-1] * (n + 1)
ok = True
ans = 0
for s in range(1, n + 1):
    if side[s] != -1:
        continue
    cnt = [0, 0]
    side[s] = 0
    q = deque([s])
    while q:
        x = q.popleft()
        cnt[side[x]] += 1
        for y in f[x]:
            if side[y] == -1:
                side[y] = 1 - side[x]
                q.append(y)
            elif side[y] == side[x]:
                ok = False
    ans += max(cnt)
print(ans if ok else -1)""")
def _f(s):      # 상자마다 그 위에 쌓을 수 있는 가장 높은 탑을 기억하며 찾는다
    n, *a = ints(s); T = sorted(_tri(a)); d = []
    for i, (w, h, g) in enumerate(T): d.append(h + max((d[j] for j in range(i) if T[j][0] < w and T[j][2] < g), default=0))
    return max(d)
def _b(s):
    n, *a = ints(s); T = _tri(a); best = 0
    for m in range(1, 1 << n):
        t = sorted(T[i] for i in range(n) if m >> i & 1)
        if all(x[0] < y[0] and x[2] < y[2] for x, y in zip(t, t[1:])): best = max(best, sum(x[1] for x in t))
    return best
def _bx(n, m, h=1000, same=0):
    o = []
    for _ in range(n): w = ri(1, m); o.append((w, ri(1, h), w if same else ri(1, m)))
    return f"{n}\n{rows(o)}"
prob((10, 4), n="상자 탑 쌓기", t="동적 계획법과 정렬", f=_f, b=_b, g=lambda: _bx(ri(1, 7), 7, 9),
 v=lambda s: (lambda n, *a: (1 <= n <= 500 and len(a) == 3 * n and 1 <= min(a) <= max(a) <= 1000, n <= 2, a[::3] == a[2::3], n <= 12, True))(*ints(s)),
 q="<p>상자 N개가 있어요. 상자마다 너비, 높이, 무게가 있어요. 상자를 한 줄로 쌓아 탑을 만들려고 해요.</p><p>어떤 상자 위에 다른 상자를 바로 올리려면, 위에 올리는 상자가 아래 상자보다 <b>너비도 좁고 무게도 가벼워야</b> 해요. 너비나 무게가 같으면 올릴 수 없어요. 상자를 눕히거나 돌릴 수 없고, 쓰지 않는 상자가 있어도 돼요.</p><p>탑의 높이는 쌓은 상자의 높이를 모두 더한 값이에요. 탑의 높이의 최댓값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 상자의 수 N이 주어져요.", "다음 N줄에 상자 하나의 너비, 높이, 무게가 공백으로 나뉘어 주어져요."], o="탑의 높이의 최댓값을 출력해요.", lim=["1 ≤ N ≤ 500", "1 ≤ 너비, 높이, 무게 ≤ 1000", "주어지는 수는 모두 정수예요."],
 sub=[(10, "N ≤ 2", lambda: ["1\n5 9 2", "2\n3 4 3\n5 6 7", "2\n3 4 9\n5 6 7", "2\n5 8 1\n5 3 9", "2\n9 1 9\n2 5 1"]), (25, "모든 상자는 너비와 무게가 같은 수예요.", lambda: [_bx(6, 5, 20, 1), _bx(100, 30, 1000, 1), _bx(500, 1000, 1000, 1), _bx(500, 200, 50, 1)]), (25, "N ≤ 12", lambda: [_bx(5, 9, 9), _bx(12, 30, 100), _bx(12, 1000, 1000), _bx(12, 5, 30)]), (40, "추가 조건이 없어요.", lambda: [_bx(500, 1000), _bx(500, 40), _bx(499, 1000, 5), _bx(200, 100), f"500\n{rows((i, ri(1, 1000), i + ri(0, 60)) for i in R.sample(range(1, 901), 500))}"])],
 ex=[("4\n5 3 5\n4 4 4\n3 2 6\n1 2 1", "아래부터 첫째, 둘째, 넷째 상자를 쌓으면 3 + 4 + 2 = 9예요. 셋째 상자는 첫째 상자보다 무거워요."), ("2\n3 5 3\n3 7 2", "너비가 같아서 하나만 쓸 수 있어요.")],
 hint="상자를 너비 순서로 세워 두면, 위에 올 수 있는 상자는 모두 앞쪽에 있어요.", sol="상자를 너비가 좁은 것부터 정렬해요. `d[i]`를 i번 상자를 <b>맨 아래</b>에 놓았을 때 가장 높은 탑의 높이라고 해요.|i번 상자 바로 위에는 i보다 앞에 있으면서 너비도 좁고 무게도 가벼운 상자 j가 올 수 있어요. 그런 j 가운데 `d[j]`가 가장 큰 것을 골라 `d[i] = d[j] + (i번 상자의 높이)`예요. 올릴 것이 없으면 자기 높이만이에요.|답은 `d[N]`이 아니라 <b>모든 d 가운데 가장 큰 값</b>이에요. 너비 순서로 세워도 너비가 같은 상자가 이웃해 있을 수 있으니, 너비가 정말로 좁은지도 꼭 확인해요.",
 cpp="""int n;
cin >> n;
vector<vector<int> > a(n, vector<int>(3));
for (int i = 0; i < n; i++) cin >> a[i][0] >> a[i][1] >> a[i][2];
sort(a.begin(), a.end());
vector<int> d(n);
int best = 0;
for (int i = 0; i < n; i++) {
    int top = 0;
    for (int j = 0; j < i; j++)
        if (a[j][0] < a[i][0] && a[j][2] < a[i][2]) top = max(top, d[j]);
    d[i] = top + a[i][1];
    best = max(best, d[i]);
}
cout << best << endl;""",
 py="""n = int(input())
a = [list(map(int, input().split())) for _ in range(n)]
a.sort()
d = []
for i in range(n):
    w, h, g = a[i]
    top = 0
    for j in range(i):
        if a[j][0] < w and a[j][2] < g and d[j] > top:
            top = d[j]
    d.append(top + h)
print(max(d))""")

HEAD = "#include <iostream>\n#include <string>\n#include <vector>\n#include <queue>\n#include <algorithm>\n#include <cstdlib>\nusing namespace std;\n\n"
wrap = lambda s, top="": HEAD + (top + "\n" if top else "") + "int main() {\n" + "".join("    " + l + "\n" for l in s.split("\n")) + "    return 0;\n}\n"
N = 4
_hs = importlib.util.spec_from_file_location("koi2hint", pathlib.Path(__file__).with_name("hint.py")); _hm = importlib.util.module_from_spec(_hs); _hs.loader.exec_module(_hm); SH = _hm.SH
def exam(i):
    out = []
    for j in range(1, N + 1):
        p = P[i, j]; R.seed(2000 + i * 100 + j); pts = sum(s[0] for s in p["sub"]); assert pts == 100 and len(SH[i, j]) == len(p["sub"]), (i, j, pts)
        tick = lambda s: re.sub("`(.*?)`", lambda m: "<code>" + m[1].replace("<", "&lt;") + "</code>", s)
        subs = [{"p": a, "c": c, "d": [[x, str(p["f"](x))] for x in g()]} for a, c, g in p["sub"]]
        out.append({"n": p["n"], "p": pts, "t": p["t"], "q": p["q"], "i": p["i"], "o": p["o"], "lim": p["lim"], "ex": [[a, str(p["f"](a)), w] for a, w in p["ex"]], "sub": subs, "h": tick(p["hint"]), "w": tick(p["sol"]), "sh": SH[i, j], "cpp": wrap(p["cpp"], p.get("top", "")), "py": p["py"] + "\n"})
    return out
