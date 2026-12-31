"""청소년 IT경시대회 알고리즘 부문 모의고사. 회마다 7문제(A~G)를 만들어 초 ABCD, 중 CDEF, 고 DEFG로 4문제씩 낸다(실제 대회도 여러 부에 같은 문제를 함께 낸다)
f: 답을 구하는 함수, b: 따로 쓴 느리고 단순한 풀이, g: b와 견줄 작은 입력, v: (모든 제약, 부분문제마다의 조건)이 맞는지 보는 함수. b, g, v는 code_test.py만 쓴다"""
import heapq, itertools, random, re
P = {}
def prob(key, **k): P[key] = k
J = lambda a: " ".join(map(str, a))
R = random.Random()
ri = lambda a, b: R.randint(a, b)
arr = lambda n, a, b: [ri(a, b) for _ in range(n)]
ints = lambda s: list(map(int, s.split()))
rows = lambda a: "\n".join(map(J, a))
D4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
def grid(n, m, base, one, w=None):      # base에서 고른 글자로 채우고, one의 글자를 서로 다른 칸에 하나씩 놓는다
    g = [R.choices(base, w)[0] for _ in range(n * m)]
    for c, i in zip(one, R.sample(range(n * m), len(one))): g[i] = c
    return "\n".join("".join(g[i * m:i * m + m]) for i in range(n))
def root(p, x):
    while p[x] != x: p[x] = p[p[x]]; x = p[x]
    return x
def web(n, m, w):      # 모두 이어진 도로망
    o = R.sample(range(1, n + 1), n); return [(o[R.randrange(max(0, i - 4), i)], o[i], w()) for i in range(1, n)] + [(*R.sample(range(1, n + 1), 2), w()) for _ in range(m - n + 1)]

# ---- 1회
def _b(s): n, a, b = ints(s); return min(i * b + max(0, n - 10 * i) * a for i in range(n // 10 + 2))
def _f(s): n, a, b = ints(s); q, r = divmod(n, 10); return min(n * a, q * b + r * a, (q + (r > 0)) * b)
prob((1, "A"), n="젤리 사기", t="수식과 조건", f=_f, b=_b, g=lambda: J([ri(1, 45), ri(1, 9), ri(1, 100)]),
 v=lambda s: (lambda n, a, b: (1 <= n <= 1000000 and 1 <= a <= 1000 and 1 <= b <= 1000, n % 10 == 0 and b <= 10 * a, b <= 10 * a, True))(*ints(s)),
 q="<p>가게에서 젤리를 낱개로는 1개에 A원, <b>10개가 든 봉지</b>로는 1봉지에 B원에 팔아요. 낱개와 봉지를 섞어 사도 돼요.</p><p>젤리를 <b>N개 이상</b> 사려고 해요. 필요한 돈의 최솟값을 구하는 프로그램을 작성해 주세요. 젤리는 남아도 괜찮아요.</p>",
 i=["첫째 줄에 필요한 젤리의 수 N, 낱개 값 A, 봉지 값 B가 공백으로 나뉘어 주어져요."], o="필요한 돈의 최솟값을 출력해요.", lim=["1 ≤ N ≤ 1000000", "1 ≤ A, B ≤ 1000", "봉지로 사는 것이 더 비쌀 수도 있어요."],
 sub=[(30, "N은 10의 배수이고, B ≤ 10 × A예요.", lambda: ["10 5 40", "30 100 1000", "1000000 1000 1000", "70 90 850"]), (30, "B ≤ 10 × A예요.", lambda: ["23 10 80", "28 10 75", "7 100 650", "9 100 1000", "999999 999 998", "1 1 1"]), (40, "추가 조건이 없어요.", lambda: ["35 10 150", "1000000 1 1000", "38 10 101", "11 60 599", "19 60 601", "999991 100 1000"])],
 ex=[("23 10 80", "2봉지와 낱개 3개를 사면 160 + 30 = 190원이에요."), ("28 10 75", "3봉지를 사면 225원이에요. 낱개 8개를 80원에 사는 것보다 봉지를 하나 더 사는 편이 싸요.")],
 hint="봉지로 채우고 남는 젤리를 낱개로 살 때와 봉지를 하나 더 살 때를 견주어 보세요. 봉지가 비싼 때도 있어요.", sol="살펴볼 방법은 세 가지예요. ① 모두 낱개로 사기 ② 봉지를 N / 10개 사고 나머지를 낱개로 사기 ③ 봉지만 사기(나머지가 있으면 한 봉지 더).|봉지 하나의 값이 낱개 10개보다 비싸면 ①이 가장 싸고, 아니면 ②와 ③ 가운데 싼 것이 답이에요. 세 값을 모두 구해 가장 작은 것을 고르면 경우를 나누지 않아도 돼요.",
 cpp="""int n, a, b;
cin >> n >> a >> b;
int q = n / 10, r = n % 10;
int ans = min(n * a, q * b + r * a);
if (r > 0) q++;
ans = min(ans, q * b);
cout << ans << endl;""",
 py="""n, a, b = map(int, input().split())
q, r = n // 10, n % 10
ans = min(n * a, q * b + r * a)
if r > 0:
    q += 1
print(min(ans, q * b))""")
def _f(s):
    l = s.split("\n"); n = int(l[0].split()[0]); a = list(range(1, n + 1))
    for c in l[1:]:
        k, *x = c.split(); x = list(map(int, x))
        if k == "S": i, j = a.index(x[0]), a.index(x[1]); a[i], a[j] = a[j], a[i]
        else: a.remove(x[0]); a.insert(0 if k == "F" else n, x[0])
    return J(a)
def _b(s):
    l = s.split("\n"); n = int(l[0].split()[0]); key = {i: i for i in range(1, n + 1)}
    for t, c in enumerate(l[1:], 1):
        k, *x = c.split(); x = list(map(int, x))
        if k == "S": key[x[0]], key[x[1]] = key[x[1]], key[x[0]]
        else: key[x[0]] = -t if k == "F" else n + t
    return J(sorted(key, key=key.get))
def _ln(n, m, ks): return "\n".join([f"{n} {m}"] + [f"S {J(R.sample(range(1, n + 1), 2))}" if k == "S" else f"{k} {ri(1, n)}" for k in R.choices(ks, k=m)])
def _v(s): l = s.split("\n"); n, m = ints(l[0]); c = [x.split() for x in l[1:]]; return (2 <= n <= 1000 and 1 <= m <= 1000 and len(c) == m and all((len(x) == 3 and x[1] != x[2] if x[0] == "S" else len(x) == 2 and x[0] in "FB") and all(1 <= int(y) <= n for y in x[1:]) for x in c), all(x[0] == "S" for x in c), all(x[0] != "S" for x in c), True)
prob((1, "B"), n="줄 바꾸기 놀이", t="배열 다루기", f=_f, b=_b, g=lambda: _ln(ri(2, 6), ri(1, 8), "FBS"), v=_v,
 q="<p>1번부터 N번까지의 학생이 번호 차례로 한 줄로 서 있어요. 선생님이 M번 명령을 해요.</p><ul><li><code>F x</code>: x번 학생이 줄의 맨 앞으로 가요.</li><li><code>B x</code>: x번 학생이 줄의 맨 뒤로 가요.</li><li><code>S x y</code>: x번 학생과 y번 학생이 자리를 바꿔요.</li></ul><p>명령이 모두 끝났을 때 줄의 앞에서부터 학생의 번호를 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 학생의 수 N과 명령의 수 M이 공백으로 나뉘어 주어져요.", "둘째 줄부터 M줄에 명령이 차례로 주어져요."], o="줄의 맨 앞에 선 학생부터 번호를 공백으로 나누어 한 줄에 출력해요.", lim=["2 ≤ N ≤ 1000", "1 ≤ M ≤ 1000", "1 ≤ x, y ≤ N, x와 y는 서로 달라요."],
 sub=[(30, "명령은 모두 S예요.", lambda: ["2 1\nS 1 2", _ln(5, 6, "S"), _ln(100, 200, "S"), _ln(1000, 1000, "S")]), (30, "명령은 F와 B뿐이에요.", lambda: ["2 1\nF 1", _ln(6, 5, "FB"), _ln(100, 300, "FB"), _ln(1000, 1000, "FB")]), (40, "추가 조건이 없어요.", lambda: [_ln(2, 9, "FBS"), _ln(10, 30, "FBS"), _ln(200, 1000, "FBS"), _ln(1000, 1000, "FBS")])],
 ex=[("5 3\nF 4\nS 1 5\nB 2", "4 1 2 3 5 → 4 5 2 3 1 → 4 5 3 1 2로 바뀌어요."), ("3 2\nB 3\nF 1", "3번은 이미 맨 뒤에, 1번은 이미 맨 앞에 있어서 바뀌지 않아요.")],
 hint="먼저 x번 학생이 지금 몇 번째에 서 있는지 찾아요.", sol="줄을 배열에 담아요. 명령마다 배열을 앞에서부터 보며 x번 학생의 자리를 찾아요.|`F x`는 그 자리의 앞에 있던 학생들을 한 칸씩 뒤로 밀고 맨 앞에 x를 넣어요. `B x`는 반대로 뒤에 있던 학생들을 한 칸씩 앞으로 당기고 맨 뒤에 x를 넣어요. `S x y`는 두 자리를 찾아 바꿔요.|한 명령에 많아야 N번쯤 움직이니 1000 × 1000번이면 충분해요.",
 cpp="""int n, m;
cin >> n >> m;
vector<int> a(n);
for (int i = 0; i < n; i++) a[i] = i + 1;
while (m--) {
    char c;
    int x, y, p = 0, q = 0;
    cin >> c >> x;
    while (a[p] != x) p++;
    if (c == 'F') {
        for (int i = p; i > 0; i--) a[i] = a[i - 1];
        a[0] = x;
    } else if (c == 'B') {
        for (int i = p; i < n - 1; i++) a[i] = a[i + 1];
        a[n - 1] = x;
    } else {
        cin >> y;
        while (a[q] != y) q++;
        a[p] = y;
        a[q] = x;
    }
}
for (int i = 0; i < n; i++) cout << a[i] << " ";
cout << endl;""",
 py="""n, m = map(int, input().split())
a = list(range(1, n + 1))
for _ in range(m):
    c = input().split()
    x = int(c[1])
    if c[0] == "F":
        a.remove(x)
        a.insert(0, x)
    elif c[0] == "B":
        a.remove(x)
        a.append(x)
    else:
        y = int(c[2])
        p, q = a.index(x), a.index(y)
        a[p], a[q] = y, x
print(*a)""")
def _f(s):
    n, k, t = s.split(); n, k = int(n), int(k); end = -1; c = 0
    for i, x in enumerate(t):
        if x == "P" and i > end:
            j = t.rfind(".", max(0, i - k), i + k + 1)
            if j < 0: return -1
            c += 1; end = j + k
    return c
def _b(s):
    n, k, t = s.split(); n, k = int(n), int(k); e = [i for i in range(n) if t[i] == "."]; p = [i for i in range(n) if t[i] == "P"]
    return next((c for c in range(len(e) + 1) for q in itertools.combinations(e, c) if all(any(abs(i - j) <= k for j in q) for i in p)), -1)
def _fl(n, k, p): return f"{n} {k}\n" + "".join("P" if R.random() < p else "." for _ in range(n))
def _fk(n, k, p):      # 늘 비출 수 있는 자료
    t = ["P" if R.random() < p else "." for _ in range(n)]
    for i in range(0, n, k + 1): t[min(n - 1, i + ri(0, k // 3))] = "."
    return f"{n} {k}\n" + "".join(t)
prob((1, "C"), n="화분에 조명 비추기", t="그리디", f=_f, b=_b, g=lambda: (lambda n: _fl(n, ri(1, min(n, 3)), R.choice([.4, .6, .8])))(ri(1, 9)),
 v=lambda s: (lambda n, k, t: (1 <= k <= n <= 10000 and len(t) == n and set(t) <= set("P."), n <= 10, k == 1, True))(int(s.split()[0]), int(s.split()[1]), s.split()[2]),
 q="<p>긴 선반이 N칸으로 나뉘어 있어요. 칸마다 화분(<code>P</code>)이 있거나 비어(<code>.</code>) 있어요. <b>빈칸에만</b> 조명을 놓을 수 있고, 조명은 놓인 칸에서 양쪽으로 <b>K칸까지</b> 비춰요. 화분이 조명을 가리지는 않아요.</p><p>모든 화분을 비추려면 조명이 적어도 몇 개 필요한지 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 칸의 수 N과 조명이 비추는 거리 K가 공백으로 나뉘어 주어져요.", "둘째 줄에 선반의 모습이 <code>P</code>와 <code>.</code>으로 공백 없이 주어져요."], o="필요한 조명 개수의 최솟값을 출력해요. 모든 화분을 비출 수 없으면 -1을 출력해요.", lim=["1 ≤ K ≤ N ≤ 10000"],
 sub=[(20, "N ≤ 10", lambda: ["1 1\nP", "1 1\n.", "5 2\nPP.PP", "10 1\nPPP.P..P.P", _fk(10, 2, .6), _fk(10, 3, .7), "7 2\nP.PPPPP"]), (30, "K = 1", lambda: [_fk(12, 1, .5), _fk(500, 1, .6), _fk(10000, 1, .7), "4 1\n.PPP", _fk(9999, 1, .4)]), (50, "추가 조건이 없어요.", lambda: [_fk(50, 4, .8), _fk(1000, 9, .9), _fk(10000, 5, .85), _fk(10000, 100, .97), _fk(10000, 30, .5), "10000 4999\n" + "P" * 4999 + "." + "P" * 5000, "10000 5000\n" + "P" * 4999 + "." + "P" * 5000])],
 ex=[("9 2\nP.P..PP.P", "4번 칸과 8번 칸에 놓으면 안 돼요. 1번 화분이 남아요. 2번 칸과 8번 칸에 놓으면 모두 비춰요."), ("6 1\nPPP.PP", "1번, 2번, 6번 화분을 비출 수 있는 빈칸이 없어요.")],
 hint="아직 비추지 않은 가장 왼쪽 화분을 보세요. 그 화분을 비추면서 오른쪽도 가장 멀리 비추려면 어디에 놓아야 할까요?", sol="아직 비추지 않은 화분 가운데 <b>가장 왼쪽</b> 것을 봐요. 이 화분은 어떤 조명으로든 꼭 비추어야 해요. 비출 수 있는 빈칸(왼쪽 K칸부터 오른쪽 K칸까지) 가운데 <b>가장 오른쪽</b>에 놓으면 다른 화분도 가장 많이 비출 수 있어요.|그런 빈칸이 없으면 답은 -1이에요. 조명을 j번 칸에 놓았으면 j + K번 칸까지는 이미 비추었으니 건너뛰어요.|빈칸을 찾을 때마다 2K칸을 모두 보면 느려질 수 있어요. x번 칸까지에서 가장 오른쪽 빈칸의 번호를 미리 배열에 적어 두면 바로 찾아요.",
 cpp="""int n, k;
string s;
cin >> n >> k >> s;
vector<int> last(n);
for (int i = 0; i < n; i++) {
    if (s[i] == '.') last[i] = i;
    else last[i] = i > 0 ? last[i - 1] : -1;
}
int end = -1, ans = 0;
for (int i = 0; i < n; i++) {
    if (s[i] == '.' || i <= end) continue;
    int j = last[min(n - 1, i + k)];
    if (j < 0 || j < i - k) {
        ans = -1;
        break;
    }
    ans++;
    end = j + k;
}
cout << ans << endl;""",
 py="""n, k = map(int, input().split())
s = input()
last = []
for i in range(n):
    if s[i] == ".":
        last.append(i)
    else:
        last.append(last[-1] if i > 0 else -1)
end = -1
ans = 0
for i in range(n):
    if s[i] == "." or i <= end:
        continue
    j = last[min(n - 1, i + k)]
    if j < 0 or j < i - k:
        ans = -1
        break
    ans += 1
    end = j + k
print(ans)""")
def _rb(s): n, m, *g = s.split(); n, m = int(n), int(m); at = {g[i][j]: (i, j) for i in range(n) for j in range(m)}; go = lambda p, d: (lambda a, b: (a, b) if 0 <= a < n and 0 <= b < m and g[a][b] != "#" else p)(p[0] + d[0], p[1] + d[1]); return n, m, g, at, go
def _f(s):
    n, m, g, at, go = _rb(s); st = (at["A"], at["B"]); d = {st: 0}; q = [st]
    for a, b in q:
        if a == b: return d[a, b]
        for x in D4:
            t = go(a, x), go(b, x)
            if t not in d: d[t] = d[a, b] + 1; q.append(t)
    return -1
def _b(s):      # 만난 상태에서 거꾸로 값을 줄여 가는 풀이
    n, m, g, at, go = _rb(s); c = [(i, j) for i in range(n) for j in range(m) if g[i][j] != "#"]; d = {(a, b): 0 if a == b else 999 for a in c for b in c}; ch = True
    while ch:
        ch = False
        for (a, b), v in d.items():
            w = min(d[go(a, x), go(b, x)] for x in D4) + 1
            if w < v: d[a, b] = w; ch = True
    v = d[at["A"], at["B"]]; return -1 if v == 999 else v
_rg = lambda n, m, p: f"{n} {m}\n" + grid(n, m, ".#", "AB", (1 - p, p))
def _rh(n, m, p, lo):      # 답이 lo 이상인 자료
    while True:
        s = _rg(n, m, p)
        if P[1, "D"]["f"](s) >= lo: return s
prob((1, "D"), n="리모컨 하나로 두 로봇", t="너비 우선 탐색", f=_f, b=_b, g=lambda: _rg(*R.choice([(1, 4), (2, 2), (2, 3), (3, 3), (1, 5)]), .25),
 v=lambda s: (lambda n, m, *g: (1 <= int(n) <= 10 and 1 <= int(m) <= 10 and len(g) == int(n) and all(len(x) == int(m) for x in g) and set("".join(g)) <= set(".#AB") and all("".join(g).count(x) == 1 for x in "AB"), n == "1", "#" not in "".join(g), True))(*s.split()),
 q="<p>세로 N칸, 가로 M칸인 방에 로봇 A와 B가 있어요. 리모컨이 하나뿐이라 <b>두 로봇이 늘 같은 명령을 함께</b> 받아요.</p><p>명령은 위, 아래, 왼쪽, 오른쪽 네 가지예요. 로봇은 명령받은 쪽으로 한 칸 움직이고, 그쪽이 벽(<code>#</code>)이거나 방의 바깥이면 <b>그 자리에 멈춰</b> 있어요. 두 로봇은 서로를 막지 않아요.</p><p>명령이 끝났을 때 두 로봇이 <b>같은 칸</b>에 있게 하려고 해요. 명령을 적어도 몇 번 해야 하는지 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 N과 M이 공백으로 나뉘어 주어져요.", "둘째 줄부터 N줄에 방의 모습이 주어져요. <code>.</code>은 빈칸, <code>#</code>은 벽, <code>A</code>와 <code>B</code>는 로봇이 처음 있는 빈칸이에요."], o="명령 횟수의 최솟값을 출력해요. 같은 칸에 있게 할 수 없으면 -1을 출력해요.", lim=["1 ≤ N, M ≤ 10", "A와 B는 꼭 하나씩 있어요."],
 sub=[(15, "N = 1", lambda: ["1 2\nAB", "1 5\n.A.B.", "1 7\nA.#.B..", "1 10\n..A....B..", "1 10\n#.A...B.#.", "1 9\n.A..B..#."]), (25, "벽(#)이 없어요.", lambda: ["2 2\nA.\n.B", "3 5\nA....\n.....\n....B", _rg(6, 7, 0), _rg(10, 10, 0), _rg(10, 9, 0)]), (60, "추가 조건이 없어요.", lambda: [_rh(5, 5, .25, 6), _rh(10, 10, .2, 12), _rh(10, 10, .3, 15), _rh(10, 10, .35, 18), "3 3\nA#.\n###\n..B", _rh(8, 10, .15, 9)])],
 ex=[("3 4\nA..#\n....\n.B..", "아래로 두 번 가면 A가 B와 같은 줄에 오고, 왼쪽으로 한 번 가면 B만 움직여 같은 칸에 모여요."), ("1 5\nA.#.B", "두 로봇 사이를 벽이 막고 있어요.")],
 hint="로봇 하나의 자리만으로는 다음을 알 수 없어요. 두 로봇의 자리를 한꺼번에 묶어 하나의 상태로 생각해 보세요.", sol="(A의 자리, B의 자리)를 하나의 <b>상태</b>로 봐요. 상태는 많아야 100 × 100 = 10000개이고, 상태마다 갈 수 있는 다음 상태는 4개예요.|처음 상태에서 너비 우선 탐색을 하면 가까운 상태부터 차례로 찾아가요. 두 자리가 같은 상태를 처음 만났을 때의 횟수가 답이에요. 끝까지 만나지 못하면 -1이에요.|칸의 번호를 `줄 × M + 칸`으로 쓰면 상태를 배열 `d[A의 번호][B의 번호]`에 담기 쉬워요.",
 top="""int n, m, d[100][100];
string g[10];
int dx[4] = {1, -1, 0, 0}, dy[4] = {0, 0, 1, -1};
int go(int p, int k) {
    int x = p / m + dx[k], y = p % m + dy[k];
    if (x < 0 || y < 0 || x >= n || y >= m || g[x][y] == '#') return p;
    return x * m + y;
}
""",
 cpp="""int a = 0, b = 0;
cin >> n >> m;
for (int i = 0; i < n; i++) {
    cin >> g[i];
    for (int j = 0; j < m; j++) {
        if (g[i][j] == 'A') a = i * m + j;
        if (g[i][j] == 'B') b = i * m + j;
    }
}
queue<pair<int, int> > q;
q.push(make_pair(a, b));
d[a][b] = 1;
int ans = -1;
while (!q.empty()) {
    a = q.front().first;
    b = q.front().second;
    q.pop();
    if (a == b) {
        ans = d[a][b] - 1;
        break;
    }
    for (int k = 0; k < 4; k++) {
        int x = go(a, k), y = go(b, k);
        if (d[x][y]) continue;
        d[x][y] = d[a][b] + 1;
        q.push(make_pair(x, y));
    }
}
cout << ans << endl;""",
 py="""from collections import deque

n, m = map(int, input().split())
g = [input() for _ in range(n)]

def go(x, y, dx, dy):
    a, b = x + dx, y + dy
    if a < 0 or b < 0 or a >= n or b >= m or g[a][b] == "#":
        return x, y
    return a, b

for i in range(n):
    for j in range(m):
        if g[i][j] == "A":
            a = (i, j)
        if g[i][j] == "B":
            b = (i, j)
d = {(a, b): 0}
q = deque([(a, b)])
ans = -1
while q:
    a, b = q.popleft()
    if a == b:
        ans = d[(a, b)]
        break
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        t = (go(a[0], a[1], dx, dy), go(b[0], b[1], dx, dy))
        if t not in d:
            d[t] = d[(a, b)] + 1
            q.append(t)
print(ans)""")
def _tm(s): n, m, *e = ints(s); return n, m, list(zip(e[::2], e[1::2]))
def _comp(n, e):
    g = [[] for _ in range(n + 1)]; c = [-1] * (n + 1); out = []
    for a, b in e: g[a].append(b); g[b].append(a)
    for i in range(1, n + 1):
        if c[i] < 0:
            c[i] = 0; q = [i]
            for x in q:
                for y in g[x]:
                    if c[y] < 0: c[y] = 1 - c[x]; q.append(y)
                    elif c[y] == c[x]: return None
            k = sum(c[x] for x in q); out.append((len(q) - k, k))
    return out
def _f(s):
    n, m, e = _tm(s); c = _comp(n, e)
    if c is None: return -1
    w = 1
    for a, b in c: w = w << a | w << b
    return min(abs(n - 2 * i) for i in range(n + 1) if w >> i & 1)
def _b(s):
    n, m, e = _tm(s); return min((abs(2 * sum(p) - n) for p in itertools.product((0, 1), repeat=n) if all(p[a - 1] != p[b - 1] for a, b in e)), default=-1)
def _te(n, parts, m, bad=False):      # parts: 덩어리마다 (한쪽, 다른 쪽) 사람 수
    o = R.sample(range(1, n + 1), n); e = set(); i = 0; G = []
    for a, b in parts: A, B = o[i:i + a], o[i + a:i + a + b]; i += a + b; G.append((A, B))
    for A, B in G:
        if A and B:
            for j, x in enumerate(A): e.add((x, B[0]) if j else (x, B[0]))
            for y in B[1:]: e.add((R.choice(A), y))
    for _ in range(20 * m):
        if len(e) >= m: break
        A, B = R.choice(G)
        if A and B: x, y = R.choice(A), R.choice(B); e.add((x, y)) if (y, x) not in e else 0
    e = [R.sample(x, 2) for x in e]
    if bad: A, B = max(G, key=lambda t: len(t[0])); e.append(R.sample(A, 2))
    R.shuffle(e); return f"{n} {len(e)}\n{rows(e)}"
def _tr(n, k, lo, hi, m, bad=False):
    p = [(ri(lo, hi), ri(1, 2)) for _ in range(k)]; r = n - sum(map(sum, p)); assert r >= 0; return _te(n, p + [(1, 0)] * r, m, bad)
def _tg():
    n = ri(2, 7); a = list(itertools.combinations(range(1, n + 1), 2)); e = R.sample(a, min(len(a), ri(1, n))); return f"{n} {len(e)}\n{rows(e)}"
def _v(s): n, m, e = _tm(s); c = _comp(n, e); p = list(range(n + 1)); [p.__setitem__(root(p, a), root(p, b)) for a, b in e]; return (2 <= n <= 200 and 1 <= m <= 1000 and len(e) == m == len({frozenset(x) for x in e}) and all(1 <= a <= n and 1 <= b <= n and a != b for a, b in e), n <= 10, len({root(p, i) for i in range(1, n + 1)}) == 1, True)
prob((1, "E"), n="두 팀 나누기", t="그래프 색칠과 동적 계획법", f=_f, b=_b, g=_tg, v=_v,
 q="<p>N명을 두 팀으로 나누려고 해요. 그런데 <b>같은 팀이 되면 안 되는 두 사람</b>의 짝이 M개 있어요. 모든 사람은 꼭 한 팀에 들어가야 해요.</p><p>두 팀의 사람 수 차이가 <b>가장 작게</b> 되도록 나눌 때, 그 차이를 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 사람의 수 N과 짝의 수 M이 공백으로 나뉘어 주어져요.", "둘째 줄부터 M줄에 같은 팀이 되면 안 되는 두 사람의 번호가 공백으로 나뉘어 주어져요."], o="두 팀의 사람 수 차이의 최솟값을 출력해요. 나눌 방법이 없으면 -1을 출력해요.", lim=["2 ≤ N ≤ 200", "1 ≤ M ≤ 1000", "사람의 번호는 1부터 N까지예요. 같은 짝이 두 번 주어지지 않아요."],
 sub=[(20, "N ≤ 10", lambda: ["2 1\n1 2", "3 3\n1 2\n2 3\n3 1", _te(9, [(4, 1), (3, 1)], 6), _te(10, [(5, 1), (2, 1), (1, 0)], 8), _te(10, [(6, 1), (1, 1), (1, 0)], 7)]), (30, "모든 사람이 짝을 따라 하나로 이어져 있어요.", lambda: [_te(12, [(9, 3)], 15), _te(100, [(70, 30)], 300), _te(200, [(101, 99)], 1000), _te(150, [(80, 70)], 400, True)]), (50, "추가 조건이 없어요.", lambda: [_tr(50, 6, 4, 6, 60), _tr(200, 12, 9, 13, 400), _tr(200, 8, 21, 22, 900), _te(200, [(60, 1), (60, 2), (60, 3), (10, 4)], 700), _tr(180, 9, 10, 17, 300, True), _te(200, [(1, 1)] * 100, 100)])],
 ex=[("6 4\n1 2\n1 3\n1 4\n5 6", "1과 5를 한 팀, 2, 3, 4와 6을 다른 팀으로 나누면 2명과 4명이에요. 5와 6을 바꾸어도 같아요."), ("3 3\n1 2\n2 3\n1 3", "세 사람이 서로 같은 팀이 될 수 없어요.")],
 hint="짝으로 이어진 사람들은 한 명의 팀만 정하면 나머지가 모두 정해져요. 덩어리마다 고를 수 있는 것은 두 가지뿐이에요.", sol="짝을 선으로 이은 그래프를 두 색으로 칠해요. 이웃한 두 사람이 같은 색이 되면 나눌 수 없으니 -1이에요.|이어진 덩어리마다 두 색의 사람 수 (a, b)가 정해져요. 첫째 팀에는 a명이나 b명 가운데 하나가 들어가요.|이제 덩어리마다 a와 b 가운데 하나씩 골라 더한 합으로 만들 수 있는 수를 `can` 배열로 구해요. 합이 i이면 두 팀은 i명과 N - i명이니 차이 |N - 2i|가 가장 작은 것을 찾아요. 덩어리마다 큰 쪽을 작은 팀에 넣는 방법은 틀릴 수 있어요.",
 cpp="""int n, m;
cin >> n >> m;
vector<vector<int> > g(n + 1);
while (m--) {
    int a, b;
    cin >> a >> b;
    g[a].push_back(b);
    g[b].push_back(a);
}
vector<int> color(n + 1, -1), can(n + 1, 0);
can[0] = 1;
bool ok = true;
for (int s = 1; s <= n; s++) {
    if (color[s] != -1) continue;
    int cnt[2] = {1, 0};
    queue<int> q;
    q.push(s);
    color[s] = 0;
    while (!q.empty()) {
        int x = q.front();
        q.pop();
        for (int i = 0; i < (int)g[x].size(); i++) {
            int y = g[x][i];
            if (color[y] == -1) {
                color[y] = 1 - color[x];
                cnt[color[y]]++;
                q.push(y);
            } else if (color[y] == color[x]) ok = false;
        }
    }
    vector<int> next(n + 1, 0);
    for (int i = 0; i <= n; i++)
        if (can[i])
            for (int t = 0; t < 2; t++)
                if (i + cnt[t] <= n) next[i + cnt[t]] = 1;
    can = next;
}
int ans = n;
for (int i = 0; i <= n; i++)
    if (can[i]) ans = min(ans, abs(n - 2 * i));
if (!ok) ans = -1;
cout << ans << endl;""",
 py="""n, m = map(int, input().split())
g = [[] for _ in range(n + 1)]
for _ in range(m):
    a, b = map(int, input().split())
    g[a].append(b)
    g[b].append(a)
color = [-1] * (n + 1)
can = {0}
ok = True
for s in range(1, n + 1):
    if color[s] != -1:
        continue
    color[s] = 0
    q = [s]
    cnt = [1, 0]
    for x in q:
        for y in g[x]:
            if color[y] == -1:
                color[y] = 1 - color[x]
                cnt[color[y]] += 1
                q.append(y)
            elif color[y] == color[x]:
                ok = False
    can = {i + c for i in can for c in cnt}
print(min(abs(n - 2 * i) for i in can) if ok else -1)""")
def _sc(s): n, q, *l = s.replace("\n", " ").split(); return int(n), int(q), list(map(int, l))
def _f(s):
    n, q, l = _sc(s); a = l[:n]; i = n; t = [0] * 16385; out = []
    def add(x, v):
        x += 1
        while x < 16385: t[x] += v; x += x & -x
    def le(x):
        x += 1; r = 0
        while x: r += t[x]; x -= x & -x
        return r
    for x in a: add(x, 1)
    for _ in range(q):
        if l[i] == 1: k, x = l[i + 1] - 1, l[i + 2]; add(a[k], -1); a[k] = x; add(x, 1); i += 3
        else: out.append(n - le(a[l[i + 1] - 1]) + 1); i += 2
    return sum(out)
def _b(s):
    n, q, l = _sc(s); a = l[:n]; i = n; out = []
    for _ in range(q):
        if l[i] == 1: a[l[i + 1] - 1] = l[i + 2]; i += 3
        else: x = a[l[i + 1] - 1]; out.append(sum(y > x for y in a) + 1); i += 2
    return sum(out)
def _sg(n, q, hi, p=.5): c = [f"1 {ri(1, n)} {ri(0, hi)}" if R.random() < p else f"2 {ri(1, n)}" for _ in range(q - 1)] + [f"2 {ri(1, n)}"]; return f"{n} {q}\n{J(arr(n, 0, hi))}\n" + "\n".join(c)
def _v(s):
    l = s.split("\n"); n, q = ints(l[0]); a = ints(l[1]); c = [ints(x) for x in l[2:]]; top = max(a + [x[2] for x in c if x[0] == 1])
    return (1 <= n <= 30000 and 1 <= q <= 30000 and len(a) == n and len(c) == q and all(len(x) == 4 - x[0] and 1 <= x[1] <= n for x in c) and 0 <= min(a) and min([x[2] for x in c if x[0] == 1] + [0]) >= 0 and top <= 10000 and any(x[0] == 2 for x in c), n <= 100 and q <= 100, top <= 10, True)
prob((1, "F"), n="실시간 등수", t="펜윅 트리", f=_f, b=_b, g=lambda: _sg(ri(1, 5), ri(1, 8), 6), v=_v,
 q="<p>게임 대회에 N명이 나왔어요. 대회가 이어지는 동안 두 가지 일이 모두 Q번 일어나요.</p><ul><li><code>1 i x</code>: i번 선수의 점수가 x점으로 바뀌어요.</li><li><code>2 i</code>: i번 선수가 지금 몇 등인지 물어봐요.</li></ul><p>등수는 <b>자기보다 점수가 높은 선수의 수에 1을 더한 값</b>이에요. 물어볼 때마다 답해야 하는 <b>등수를 모두 더한 값</b>을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 선수의 수 N과 일의 수 Q가 공백으로 나뉘어 주어져요.", "둘째 줄에 1번부터 N번까지 선수의 처음 점수가 공백으로 나뉘어 주어져요.", "셋째 줄부터 Q줄에 일어난 일이 차례로 주어져요."], o="<code>2 i</code>가 나올 때마다 구한 등수를 모두 더해 출력해요.", lim=["1 ≤ N, Q ≤ 30000", "0 ≤ 점수 ≤ 10000", "2 i는 한 번 이상 나와요."],
 sub=[(20, "N ≤ 100, Q ≤ 100", lambda: ["1 1\n0\n2 1", _sg(5, 10, 3), _sg(100, 100, 10000), _sg(100, 100, 50)]), (30, "점수는 늘 10점 이하예요.", lambda: [_sg(1000, 1000, 10), _sg(10000, 5000, 10, .4)]), (50, "추가 조건이 없어요.", lambda: [_sg(3000, 3000, 10000), _sg(30000, 30000, 10000, .1)])],
 ex=[("4 5\n30 50 50 10\n2 1\n1 4 60\n2 1\n2 2\n2 4", "처음에 1번은 3등이에요. 4번이 60점이 되면 1번은 4등으로 밀리고, 2번은 2등, 4번은 1등이에요. 물어본 등수 3, 4, 2, 1을 더하면 10이에요."), ("3 1\n7 7 7\n2 3", "점수가 모두 같으면 모두 1등이라 답은 1이에요.")],
 hint="점수마다 몇 명이 있는지 세어 두면 어떨까요? 그러면 등수는 어떤 구간의 합이 돼요.", sol="물어볼 때마다 모든 선수를 살펴보면 30000 × 30000번, 곧 9억 번이라 느려요.|점수 x인 선수의 수를 `cnt[x]`라고 하면, 등수는 `cnt[x + 1]`부터 `cnt[10000]`까지의 합에 1을 더한 값이에요. 점수가 바뀌면 두 칸만 고치면 돼요. 점수가 10점 이하이면 이 방법만으로도 충분해요.|<b>한 칸을 고치는 일</b>과 <b>구간의 합을 구하는 일</b>을 모두 빠르게 하려면 펜윅 트리(또는 세그먼트 트리)를 써요. 두 일 모두 14번쯤이면 끝나요. 선수의 수에서 x점 이하인 사람의 수를 빼면 x점보다 높은 사람의 수가 나와요.|파이썬에서는 펜윅 트리의 반복이 느릴 수 있어요. 대신 점수를 <b>정렬한 리스트</b>로 두고 `bisect`로 자리를 찾아요. x점 이하인 사람의 수를 바로 알 수 있고, 점수가 바뀌면 하나를 빼고 제자리에 넣어요.",
 top="""int t[10002];
void add(int x, int v) {
    for (x++; x <= 10001; x += x & -x) t[x] += v;
}
int sum(int x) {
    int r = 0;
    for (x++; x > 0; x -= x & -x) r += t[x];
    return r;
}
""",
 cpp="""int n, q, ans = 0;
cin >> n >> q;
vector<int> a(n + 1);
for (int i = 1; i <= n; i++) {
    cin >> a[i];
    add(a[i], 1);
}
while (q--) {
    int c, i;
    cin >> c >> i;
    if (c == 1) {
        add(a[i], -1);
        cin >> a[i];
        add(a[i], 1);
    } else {
        ans += n - sum(a[i]) + 1;
    }
}
cout << ans << endl;""",
 py="""import sys
from bisect import bisect_left, bisect_right, insort
input = sys.stdin.readline

n, q = map(int, input().split())
a = [0] + list(map(int, input().split()))
b = sorted(a[1:])
ans = 0
for _ in range(q):
    c = list(map(int, input().split()))
    i = c[1]
    if c[0] == 1:
        del b[bisect_left(b, a[i])]
        a[i] = c[2]
        insort(b, a[i])
    else:
        ans += n - bisect_right(b, a[i]) + 1
print(ans)""")
def _ts(s): n, *l = ints(s); return n, l[:n], list(zip(l[n::2], l[n + 1::2]))
def _f(s):
    n, c, e = _ts(s); g = [[] for _ in range(n + 1)]; p = [0] * (n + 1); o = [1]
    for a, b in e: g[a].append(b); g[b].append(a)
    for x in o:
        for y in g[x]:
            if y != p[x]: p[y] = x; o.append(y)
    y, z = [0] + c, [0] * (n + 1)
    for x in reversed(o[1:]): z[p[x]] += y[x]; y[p[x]] += min(y[x], z[x])
    return min(y[1], z[1])
def _b(s):
    n, c, e = _ts(s); return min(sum(c[i] for i in range(n) if m >> i & 1) for m in range(1 << n) if all(m >> a - 1 & 1 or m >> b - 1 & 1 for a, b in e))
def _tt(n, hi, back=5, line=False):
    e = [(i, i + 1) for i in range(1, n)] if line else [R.sample(x, 2) for o in [R.sample(range(1, n + 1), n)] for x in [(o[R.randrange(max(0, i - back), i)], o[i]) for i in range(1, n)]]
    if not line: R.shuffle(e)
    return f"{n}\n{J(arr(n, 1, hi))}\n{rows(e)}"
def _v(s):
    n, c, e = _ts(s); p = list(range(n + 1))
    for a, b in e: p[root(p, a)] = root(p, b)
    return (2 <= n <= 5000 and len(c) == n and 1 <= min(c) <= max(c) <= 1000 and len(e) == n - 1 and len({root(p, i) for i in range(1, n + 1)}) == 1, n <= 15, e == [(i, i + 1) for i in range(1, n)], True)
prob((1, "G"), n="전시관 카메라", t="트리에서 동적 계획법", f=_f, b=_b, g=lambda: _tt(ri(2, 9), 9), v=_v,
 q="<p>전시관에 방이 N개 있고, 방들은 복도 N - 1개로 모두 이어져 있어요. 어느 방에서든 다른 모든 방으로 갈 수 있어요.</p><p>방에 카메라를 달면 <b>그 방과 바로 이어진 모든 복도</b>를 볼 수 있어요. i번 방에 카메라를 다는 데는 c<sub>i</sub>원이 들어요.</p><p>모든 복도를 볼 수 있게 카메라를 달 때 드는 돈의 최솟값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 방의 수 N이 주어져요.", "둘째 줄에 1번부터 N번까지 방의 카메라 값이 공백으로 나뉘어 주어져요.", "셋째 줄부터 N - 1줄에 복도로 이어진 두 방의 번호가 공백으로 나뉘어 주어져요."], o="드는 돈의 최솟값을 출력해요.", lim=["2 ≤ N ≤ 5000", "1 ≤ 카메라 값 ≤ 1000"],
 sub=[(20, "N ≤ 15", lambda: ["2\n5 3\n2 1", _tt(7, 9), _tt(15, 10), _tt(15, 100, 15), _tt(14, 5, 2)]), (30, "i번째 복도는 i번 방과 i + 1번 방을 이어요.", lambda: [_tt(20, 10, line=True), _tt(1000, 1000, line=True), _tt(5000, 1000, line=True), _tt(5000, 3, line=True)]), (50, "추가 조건이 없어요.", lambda: [_tt(100, 100), _tt(5000, 1000, 5000), _tt(5000, 1000, 3), _tt(5000, 10, 60)])],
 ex=[("5\n4 1 9 2 3\n1 2\n2 3\n3 4\n3 5", "2번, 4번, 5번 방에 달면 1 + 2 + 3 = 6원이에요."), ("4\n10 2 2 2\n1 2\n1 3\n1 4", "1번 방에 다는 것보다 2번, 3번, 4번 방에 다는 것이 싸요.")],
 hint="한 방에 카메라를 달지 않으면, 그 방과 이어진 방에는 모두 달아야 해요. 방마다 '달았을 때'와 '달지 않았을 때'를 나누어 구해 보세요.", sol="1번 방을 뿌리로 하는 트리로 봐요. 방 x와 그 아래 방들만 생각할 때 드는 가장 적은 돈을 두 가지로 구해요. `y[x]`는 x에 카메라를 달았을 때, `z[x]`는 달지 않았을 때예요.|x에 달지 않으면 자식 방에는 모두 달아야 하니 `z[x] = y[자식]의 합`이에요. x에 달면 자식은 어느 쪽이든 되니 `y[x] = c[x] + min(y[자식], z[자식])의 합`이에요. 답은 `y[1]`과 `z[1]` 가운데 작은 값이에요.|방이 한 줄로 길게 이어지면 재귀가 너무 깊어질 수 있어요. 뿌리에서 가까운 방부터 차례를 적어 두고 <b>거꾸로</b> 계산하면 재귀 없이 구할 수 있어요.",
 cpp="""int n;
cin >> n;
vector<int> y(n + 1), z(n + 1, 0), p(n + 1, 0), order;
vector<vector<int> > g(n + 1);
for (int i = 1; i <= n; i++) cin >> y[i];
for (int i = 1; i < n; i++) {
    int a, b;
    cin >> a >> b;
    g[a].push_back(b);
    g[b].push_back(a);
}
order.push_back(1);
for (int i = 0; i < (int)order.size(); i++) {
    int x = order[i];
    for (int j = 0; j < (int)g[x].size(); j++) {
        if (g[x][j] == p[x]) continue;
        p[g[x][j]] = x;
        order.push_back(g[x][j]);
    }
}
for (int i = n - 1; i > 0; i--) {
    int x = order[i];
    z[p[x]] += y[x];
    y[p[x]] += min(y[x], z[x]);
}
cout << min(y[1], z[1]) << endl;""",
 py="""import sys
input = sys.stdin.readline

n = int(input())
y = [0] + list(map(int, input().split()))
z = [0] * (n + 1)
p = [0] * (n + 1)
g = [[] for _ in range(n + 1)]
for _ in range(n - 1):
    a, b = map(int, input().split())
    g[a].append(b)
    g[b].append(a)
order = [1]
for x in order:
    for t in g[x]:
        if t != p[x]:
            p[t] = x
            order.append(t)
for x in reversed(order[1:]):
    z[p[x]] += y[x]
    y[p[x]] += min(y[x], z[x])
print(min(y[1], z[1]))""")

# ---- 2회
_ce = lambda a, b: -(-a // b)
_f = lambda s: (lambda w, h, a, b: min(_ce(w, a) * _ce(h, b), _ce(w, b) * _ce(h, a)))(*ints(s))
def _b(s): w, h, a, b = ints(s); return min(sum(1 for _ in range(0, w, x) for _ in range(0, h, y)) for x, y in ((a, b), (b, a)))
prob((2, "A"), n="벽에 타일 붙이기", t="수식과 조건", f=_f, b=_b, g=lambda: J([ri(1, 30), ri(1, 30), ri(1, 9), ri(1, 9)]),
 v=lambda s: (lambda w, h, a, b: (min(w, h, a, b) >= 1 and max(w, h, a, b) <= 10000, a == b, all(x % y == 0 for x in (w, h) for y in (a, b)), True))(*ints(s)),
 q="<p>가로 W, 세로 H인 벽에 두 변의 길이가 A와 B인 직사각형 타일을 왼쪽 아래 구석부터 빈틈없이 붙여요. 타일은 <b>모두 같은 방향</b>으로 붙이고, 어느 방향으로 붙일지는 정할 수 있어요.</p><p>벽 밖으로 나가는 부분은 잘라 내요. 잘라 낸 조각은 다시 쓰지 않아요. 필요한 타일 개수의 최솟값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 W, H, A, B가 공백으로 나뉘어 주어져요."], o="필요한 타일 개수의 최솟값을 출력해요.", lim=["1 ≤ W, H, A, B ≤ 10000", "주어지는 수는 모두 정수예요."],
 sub=[(30, "A = B", lambda: ["10 10 5 5", "10 7 3 3", "1 1 10000 10000", "10000 10000 1 1", "9999 5001 100 100"]), (30, "W와 H는 모두 A와 B의 배수예요.", lambda: ["12 24 3 4", "6 6 2 3", "10000 5000 50 20", "840 420 12 35"]), (40, "추가 조건이 없어요.", lambda: ["10 7 4 3", "7 10 4 3", "10000 9999 7 3", "5 100 6 1", "31 17 10 6", "10000 10000 9999 1"])],
 ex=[("10 7 4 3", "가로로 4씩 놓으면 3 × 3 = 9개, 가로로 3씩 놓으면 4 × 2 = 8개예요."), ("6 4 2 2", "3 × 2 = 6개면 딱 맞아요.")],
 hint="가로로 몇 개가 필요한지 구할 때, 딱 나누어떨어지지 않으면 하나가 더 필요해요.", sol="가로 길이 W를 A로 채우려면 W ÷ A를 <b>올림</b>한 만큼 필요해요. 정수로 올림하려면 `(W + A - 1) / A`로 계산해요.|가로에 A, 세로에 B가 오게 붙일 때와 가로에 B, 세로에 A가 오게 붙일 때를 모두 계산해 작은 쪽을 답해요. 넓이를 나누기만 하면 잘라 내는 조각을 생각하지 못해 틀려요.",
 cpp="""int w, h, a, b;
cin >> w >> h >> a >> b;
int x = ((w + a - 1) / a) * ((h + b - 1) / b);
int y = ((w + b - 1) / b) * ((h + a - 1) / a);
cout << min(x, y) << endl;""",
 py="""w, h, a, b = map(int, input().split())
x = ((w + a - 1) // a) * ((h + b - 1) // b)
y = ((w + b - 1) // b) * ((h + a - 1) // a)
print(min(x, y))""")
def _f(s):
    o = []; big = False
    for c in s.split()[1]:
        if c == "^": big = not big
        elif c == "<": o = o[:-1] if len(o) < 99 else (o.pop(), o)[1]
        else: o.append(c.upper() if big else c)
    return "".join(o) or "EMPTY"
def _b(s):
    t = s.split()[1]; o = ""; k = 0
    for i in range(len(t) - 1, -1, -1):
        if t[i] == "<": k += 1
        elif t[i] != "^":
            if k: k -= 1
            else: o = (t[i].upper() if t[:i].count("^") % 2 else t[i]) + o
    return o or "EMPTY"
def _ky(n, w): t = "".join(R.choice("abcdefghijklmnopqrstuvwxyz") if c == "a" else c for c in R.choices("a<^", w, k=n)); return f"{n}\n{t}"
prob((2, "B"), n="별난 자판", t="문자열 다루기", f=_f, b=_b, g=lambda: _ky(ri(1, 9), (3, 2, 2)),
 v=lambda s: (lambda n, t: (1 <= n <= 10000 and len(t) == n and re.fullmatch("[a-z<^]+", t) is not None, "<" not in t, "^" not in t, True))(int(s.split()[0]), s.split()[1]),
 q="<p>별난 자판에는 알파벳 단추 26개와 특별한 단추 2개가 있어요.</p><ul><li>알파벳 단추를 누르면 그 글자가 맨 뒤에 써져요. 처음에는 소문자로 써져요.</li><li><code>^</code>를 누르면 대문자와 소문자가 바뀌어요. 소문자로 쓰고 있었으면 <b>그 뒤로</b> 대문자로 써지고, 다시 누르면 소문자로 돌아가요.</li><li><code>&lt;</code>를 누르면 맨 뒤의 글자 하나가 지워져요. 글자가 없으면 아무 일도 일어나지 않아요.</li></ul><p>누른 단추를 보고 마지막에 화면에 남은 글자를 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 단추를 누른 횟수 N이 주어져요.", "둘째 줄에 누른 단추 N개가 차례로 공백 없이 주어져요. 알파벳은 소문자로 주어져요."], o="화면에 남은 글자를 출력해요. 한 글자도 없으면 <code>EMPTY</code>를 출력해요.", lim=["1 ≤ N ≤ 10000"],
 sub=[(30, "<를 누르지 않아요.", lambda: ["5\nhello", "7\n^k^orea", _ky(100, (5, 0, 1)), _ky(10000, (8, 0, 1)), "3\n^^^"]), (30, "^를 누르지 않아요.", lambda: ["6\nab<<<c", "1\n<", _ky(100, (4, 1, 0)), _ky(10000, (3, 2, 0)), "4\nab<<"]), (40, "추가 조건이 없어요.", lambda: ["8\na^b<c^<d", _ky(50, (5, 2, 1)), _ky(10000, (5, 2, 1)), _ky(9999, (3, 2, 2)), "6\n^a<<^b"])],
 ex=[("9\ncat<^r<ow", "cat에서 t를 지우고 대문자로 바꿔요. R을 썼다가 지우고 O와 W를 써요."), ("5\nab<<<", "세 번째로 지울 때는 글자가 없어서 아무 일도 일어나지 않아요.")],
 hint="지금 대문자로 쓰는지 소문자로 쓰는지를 변수 하나에 담아 두세요. 글자를 지워도 이 상태는 바뀌지 않아요.", sol="단추를 앞에서부터 하나씩 보며 그대로 따라 해요. 화면의 글자는 문자열에, 대문자로 쓰는 중인지는 참과 거짓을 담는 변수에 적어요.|`<`를 만났을 때 글자가 있는지 먼저 살펴봐야 해요. `^`는 화면의 글자를 바꾸지 않고 다음에 쓸 글자만 바꿔요.|마지막에 문자열이 비어 있으면 `EMPTY`를 출력해요. 맨 뒤에 넣고 맨 뒤에서 빼니 스택과 같아요.",
 cpp="""int n;
string s;
cin >> n >> s;
vector<char> a;
bool big = false;
for (int i = 0; i < n; i++) {
    if (s[i] == '^') big = !big;
    else if (s[i] == '<') {
        if (!a.empty()) a.pop_back();
    } else if (big) a.push_back((char)(s[i] - 'a' + 'A'));
    else a.push_back(s[i]);
}
if (a.empty()) cout << "EMPTY";
for (int i = 0; i < (int)a.size(); i++) cout << a[i];
cout << endl;""",
 py="""n = int(input())
s = input()
a = []
big = False
for c in s:
    if c == "^":
        big = not big
    elif c == "<":
        if a:
            a.pop()
    elif big:
        a.append(c.upper())
    else:
        a.append(c)
print("".join(a) if a else "EMPTY")""")
def _f(s):
    n, k, *a = ints(s); lo, hi = 0, sum(a) // k
    while lo < hi:
        m = (lo + hi + 1) // 2
        if sum(min(x, m) for x in a) >= m * k: lo = m
        else: hi = m - 1
    return lo
def _b(s):
    n, k, *a = ints(s); c = 0
    while True:
        a.sort(reverse=True)
        if a[k - 1] == 0: return c
        for i in range(k): a[i] -= 1
        c += 1
_st = lambda n, k, a, b, big=0: (lambda x: f"{n} {k}\n{J(R.sample(x, n))}")(arr(n - big, a, b) + arr(big, 90000, 100000))
prob((2, "C"), n="스티커 세트 만들기", t="이분 탐색", f=_f, b=_b, g=lambda: (lambda n: _st(n, ri(1, n), 0, 9))(ri(1, 6)),
 v=lambda s: (lambda n, k, *a: (1 <= k <= n <= 5000 and len(a) == n and 0 <= min(a) and max(a) <= 100000, n <= 10 and max(a) <= 10, k == 2, True))(*ints(s)),
 q="<p>문구점에 스티커가 N종류 있고, 종류마다 남은 장수가 달라요. <b>서로 다른 종류 K장</b>을 묶어 한 세트로 팔려고 해요. 세트마다 들어가는 종류는 달라도 돼요.</p><p>세트를 가장 많이 만들면 몇 개를 만들 수 있는지 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 종류의 수 N과 한 세트에 넣을 장수 K가 공백으로 나뉘어 주어져요.", "둘째 줄에 종류마다 남은 장수 N개가 공백으로 나뉘어 주어져요."], o="만들 수 있는 세트 수의 최댓값을 출력해요.", lim=["1 ≤ K ≤ N ≤ 5000", "0 ≤ 남은 장수 ≤ 100000"],
 sub=[(20, "N ≤ 10이고, 남은 장수는 모두 10 이하예요.", lambda: ["1 1\n7", "3 3\n2 0 5", _st(6, 3, 0, 10), _st(10, 4, 1, 10), "4 3\n10 10 1 1"]), (30, "K = 2", lambda: ["2 2\n5 8", "3 2\n10 3 4", _st(100, 2, 0, 100000), _st(5000, 2, 0, 15, 1), _st(5000, 2, 0, 100000)]), (50, "추가 조건이 없어요.", lambda: [_st(50, 7, 0, 1000, 3), _st(5000, 100, 0, 100000), _st(5000, 4000, 0, 100000), _st(5000, 40, 0, 300, 35), _st(5000, 5000, 1, 100000), _st(1000, 1, 0, 100000)])],
 ex=[("4 3\n5 3 2 2", "5 + 3 + 2 + 2 = 12장이지만 세트는 4개가 아니라 3개예요. 첫째 종류는 한 세트에 한 장씩만 들어갈 수 있어요."), ("3 2\n10 3 4", "첫째 종류와 다른 종류를 짝지어 7세트를 만들어요.")],
 hint="세트를 T개 만들 수 있는지 묻는 문제로 바꾸어 보세요. T개를 만들 때 한 종류는 많아야 몇 장 쓸 수 있나요?", sol="세트를 T개 만든다고 정해 봐요. 한 세트에 같은 종류는 한 장만 들어가니, 한 종류는 아무리 많아도 <b>T장까지만</b> 쓸 수 있어요. 그래서 쓸 수 있는 장수는 min(남은 장수, T)의 합이고, 이 합이 T × K 이상이면 T개를 만들 수 있어요.|T개를 만들 수 있으면 T보다 적게도 만들 수 있으니, 가장 큰 T를 이분 탐색으로 찾아요. T는 모두 더한 장수를 K로 나눈 몫보다 클 수 없어요.|많이 남은 것부터 K장씩 직접 꺼내는 방법도 답은 맞지만 장수가 많으면 오래 걸려요.",
 cpp="""int n, k, total = 0;
cin >> n >> k;
vector<int> a(n);
for (int i = 0; i < n; i++) {
    cin >> a[i];
    total += a[i];
}
int lo = 0, hi = total / k;
while (lo < hi) {
    int mid = lo + (hi - lo + 1) / 2, s = 0;
    for (int i = 0; i < n; i++) s += min(a[i], mid);
    if (s / k >= mid) lo = mid;
    else hi = mid - 1;
}
cout << lo << endl;""",
 py="""n, k = map(int, input().split())
a = list(map(int, input().split()))
lo, hi = 0, sum(a) // k
while lo < hi:
    mid = (lo + hi + 1) // 2
    if sum(min(x, mid) for x in a) >= mid * k:
        lo = mid
    else:
        hi = mid - 1
print(lo)""")
def _sl(s): n, m, k, *g = s.split(); return int(n), int(m), int(k), g, {g[i][j]: (i, j) for i in range(int(n)) for j in range(int(m))}
def _f(s):
    n, m, k, g, at = _sl(s); d = {at["A"]: 0}; q = [(0, at["A"])]
    while q:
        t, (x, y) = heapq.heappop(q)
        if d[x, y] < t: continue
        if (x, y) == at["B"]: return t
        for a, b in D4:
            u, v = x + a, y + b
            if 0 <= u < n and 0 <= v < m and g[u][v] != "#":
                w = t + 1
                if g[u][v] == "T": w = -(-w // k) * k
                if w < d.get((u, v), 1e9): d[u, v] = w; heapq.heappush(q, (w, (u, v)))
    return -1
def _b(s):
    n, m, k, g, at = _sl(s); S = {at["A"]}
    for t in range(n * m * k + 2):
        if at["B"] in S: return t
        S |= {(x + a, y + b) for x, y in S for a, b in D4 if 0 <= x + a < n and 0 <= y + b < m and (g[x + a][y + b] in ".AB" or g[x + a][y + b] == "T" and (t + 1) % k == 0)}
    return -1
_sg2 = lambda n, m, k, p, q: f"{n} {m} {k}\n" + grid(n, m, ".#T", "AB", (1 - p - q, p, q))
def _sh(n, m, k, p, q, lo):
    while True:
        s = _sg2(n, m, k, p, q)
        if P[2, "D"]["f"](s) >= lo: return s
prob((2, "D"), n="신호등 골목", t="너비 우선 탐색", f=_f, b=_b, g=lambda: _sg2(ri(1, 4), ri(2, 4), ri(2, 4), .2, .35),
 v=lambda s: (lambda n, m, k, *g: (1 <= int(n) <= 30 and 1 <= int(m) <= 30 and 2 <= int(k) <= 10 and len(g) == int(n) and all(len(x) == int(m) for x in g) and set("".join(g)) <= set(".#TAB") and all("".join(g).count(x) == 1 for x in "AB"), "T" not in "".join(g), k == "2", True))(*s.split()),
 q="<p>세로 N칸, 가로 M칸인 마을 지도가 있어요. 0초에 A에서 출발해 B까지 가려고 해요. 1초마다 위, 아래, 왼쪽, 오른쪽의 이웃한 칸으로 움직이거나 <b>그 자리에서 기다릴</b> 수 있어요.</p><p>벽(<code>#</code>)에는 들어갈 수 없어요. 신호등이 있는 칸(<code>T</code>)에는 <b>도착하는 시각이 K의 배수일 때만</b> 들어갈 수 있어요. 들어간 다음에는 언제든지 나가도 되고 기다려도 돼요.</p><p>B에 도착하는 가장 빠른 시각을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 N, M, K가 공백으로 나뉘어 주어져요.", "둘째 줄부터 N줄에 지도가 주어져요. <code>.</code>은 길, <code>#</code>은 벽, <code>T</code>는 신호등이 있는 칸, <code>A</code>는 출발하는 칸, <code>B</code>는 도착하는 칸이에요."], o="B에 도착하는 가장 빠른 시각을 출력해요. 갈 수 없으면 -1을 출력해요.", lim=["1 ≤ N, M ≤ 30", "2 ≤ K ≤ 10", "A와 B는 꼭 하나씩 있어요."],
 sub=[(20, "신호등이 있는 칸이 없어요.", lambda: ["1 2 2\nAB", "3 3 5\nA#.\n.#.\n..B", "2 3 4\nA#B\n.#.", _sh(10, 10, 3, .3, 0, 15), _sh(30, 30, 7, .3, 0, 40)]), (30, "K = 2", lambda: ["1 3 2\nATB", "1 6 2\nA.T.TB", _sh(10, 10, 2, .2, .3, 14), _sh(30, 30, 2, .2, .4, 45), _sh(30, 30, 2, .3, .2, 45)]), (50, "추가 조건이 없어요.", lambda: ["1 5 5\nATTTB", "3 5 10\nA.T.B\n.###.\n.....", _sh(12, 12, 4, .2, .4, 25), _sh(30, 30, 10, .15, .45, 60), _sh(30, 30, 7, .25, .25, 60), _sh(30, 30, 5, .1, .6, 60), "2 4 3\nAT#B\nT.#T"])],
 ex=[("1 5 3\nA.T.B", "1초에 둘째 칸으로 가고 1초를 기다렸다가 3초에 신호등 칸에 들어가요. 5초에 B에 도착해요."), ("3 3 10\nATB\n.#.\n...", "신호등을 지나면 11초가 걸려요. 돌아가면 6초예요.")],
 hint="같은 칸이라도 도착한 시각을 K로 나눈 나머지가 다르면 다음에 할 수 있는 일이 달라요.", sol="칸의 자리에 <b>지금 시각을 K로 나눈 나머지</b>를 더해 (줄, 칸, 나머지)를 하나의 상태로 봐요. 상태는 많아야 30 × 30 × 10 = 9000개예요.|기다리기도 1초가 걸리는 움직임이니, 움직이는 방법은 다섯 가지이고 모두 1초예요. 그래서 너비 우선 탐색으로 가장 빠른 시각을 구할 수 있어요. 신호등 칸에는 다음 나머지가 0일 때만 들어가요.|신호등을 피해 돌아가는 길이 더 빠를 수도 있으니, 신호등이 없는 것처럼 짧은 길을 찾고 나서 기다리는 시간을 더하면 틀려요.",
 top="""int d[30][30][10];
int dx[5] = {1, -1, 0, 0, 0}, dy[5] = {0, 0, 1, -1, 0};
""",
 cpp="""int n, m, k;
cin >> n >> m >> k;
vector<string> g(n);
queue<int> q;
for (int i = 0; i < n; i++) {
    cin >> g[i];
    for (int j = 0; j < m; j++)
        if (g[i][j] == 'A') {
            d[i][j][0] = 1;
            q.push(i * 900 + j * 30);
        }
}
int ans = -1;
while (!q.empty()) {
    int s = q.front();
    q.pop();
    int x = s / 900, y = s / 30 % 30, r = s % 30;
    if (g[x][y] == 'B') {
        ans = d[x][y][r] - 1;
        break;
    }
    int t = (r + 1) % k;
    for (int i = 0; i < 5; i++) {
        int a = x + dx[i], b = y + dy[i];
        if (a < 0 || b < 0 || a >= n || b >= m || g[a][b] == '#') continue;
        if (i < 4 && g[a][b] == 'T' && t != 0) continue;
        if (d[a][b][t]) continue;
        d[a][b][t] = d[x][y][r] + 1;
        q.push(a * 900 + b * 30 + t);
    }
}
cout << ans << endl;""",
 py="""from collections import deque

n, m, k = map(int, input().split())
g = [input() for _ in range(n)]
d = {}
q = deque()
for i in range(n):
    for j in range(m):
        if g[i][j] == "A":
            d[(i, j, 0)] = 0
            q.append((i, j, 0))
ans = -1
while q:
    x, y, r = q.popleft()
    now = d[(x, y, r)]
    if g[x][y] == "B":
        ans = now
        break
    t = (r + 1) % k
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (0, 0)):
        a, b = x + dx, y + dy
        if a < 0 or b < 0 or a >= n or b >= m or g[a][b] == "#":
            continue
        if (dx or dy) and g[a][b] == "T" and t != 0:
            continue
        if (a, b, t) not in d:
            d[(a, b, t)] = now + 1
            q.append((a, b, t))
print(ans)""")
def _br(s): l = s.split("\n"); n, m, q = ints(l[0]); return n, m, q, [tuple(ints(x)) for x in l[1:m + 1]], ints(l[m + 1])
def _f(s):
    n, m, q, e, c = _br(s); p = list(range(n + 1)); cut = set(c); k = n; out = []
    def join(i):
        nonlocal k
        a, b = root(p, e[i - 1][0]), root(p, e[i - 1][1])
        if a != b: p[a] = b; k -= 1
    for i in range(1, m + 1):
        if i not in cut: join(i)
    for i in reversed(c): out.append(k); join(i)
    return sum(out)
def _b(s):
    n, m, q, e, c = _br(s); out = []
    for t in range(1, q + 1):
        E = [x for i, x in enumerate(e, 1) if i not in c[:t]]; seen = set(); k = 0
        for i in range(1, n + 1):
            if i not in seen:
                k += 1; st = [i]; seen.add(i)
                while st:
                    x = st.pop()
                    for a, b in E:
                        for u, v in ((a, b), (b, a)):
                            if u == x and v not in seen: seen.add(v); st.append(v)
        out.append(k)
    return sum(out)
def _bg(n, m, q, line=False): e = [(i, i + 1) for i in range(1, n)] if line else [x[:2] for x in web(n, m, lambda: 1)] if m >= n - 1 else [R.sample(range(1, n + 1), 2) for _ in range(m)]; m = len(e); return f"{n} {m} {q}\n{rows(e)}\n{J(R.sample(range(1, m + 1), q))}"
def _v(s): n, m, q, e, c = _br(s); return (2 <= n <= 20000 and 1 <= q <= m <= 20000 and len(e) == m and all(1 <= a <= n and 1 <= b <= n and a != b for a, b in e) and len(c) == q == len(set(c)) and 1 <= min(c) <= max(c) <= m, n <= 50 and m <= 50, e == [(i, i + 1) for i in range(1, n)], True)
prob((2, "E"), n="끊어지는 다리", t="서로소 집합", f=_f, b=_b, g=lambda: (lambda n, m: _bg(n, m, ri(1, m)))(ri(2, 6), ri(1, 8)), v=_v,
 q="<p>섬 N개와 다리 M개가 있어요. 태풍이 와서 하루에 하나씩 모두 Q개의 다리가 끊어져요. 끊어진 다리는 다시 이어지지 않아요.</p><p>다리로 서로 오갈 수 있는 섬들을 한 <b>묶음</b>이라고 해요. 다리가 하나도 없는 섬은 혼자서 한 묶음이에요. 날마다 다리가 끊어진 뒤에 묶음이 몇 개인지 세어요. 첫째 날부터 Q째 날까지 <b>센 수를 모두 더한 값</b>을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 N, M, Q가 공백으로 나뉘어 주어져요.", "둘째 줄부터 M줄에 1번부터 M번까지 다리가 잇는 두 섬의 번호가 공백으로 나뉘어 주어져요.", "그다음 줄에 끊어지는 다리의 번호 Q개가 끊어지는 차례대로 공백으로 나뉘어 주어져요."], o="날마다 센 묶음의 수를 모두 더해 출력해요.", lim=["2 ≤ N ≤ 20000", "1 ≤ Q ≤ M ≤ 20000", "같은 두 섬을 잇는 다리가 여러 개 있을 수 있어요. 끊어지는 다리의 번호는 모두 달라요."],
 sub=[(20, "N, M ≤ 50", lambda: ["2 1 1\n1 2\n1", "3 3 3\n1 2\n1 2\n2 3\n2 3 1", _bg(10, 14, 9), _bg(50, 50, 50), _bg(50, 30, 20)]), (30, "M = N - 1이고, i번 다리는 i번 섬과 i + 1번 섬을 이어요.", lambda: [_bg(10, 9, 5, True), _bg(1000, 999, 999, True), _bg(5000, 4999, 3000, True)]), (50, "추가 조건이 없어요.", lambda: [_bg(1000, 2000, 1500), _bg(4000, 3500, 3000), _bg(18000, 20000, 20000)])],
 ex=[("4 4 3\n1 2\n2 3\n3 1\n3 4\n1 4 2", "1번 다리가 끊어져도 3번 섬을 지나 오갈 수 있어서 묶음은 1개예요. 4번 다리가 끊어지면 4번 섬이 떨어져 2개, 2번 다리가 끊어지면 3개예요. 1 + 2 + 3 = 6이에요."), ("3 1 1\n1 2\n1", "처음부터 3번 섬은 혼자였어요. 다리가 끊어지면 묶음은 3개예요.")],
 hint="끊는 것은 어렵지만 잇는 것은 쉬워요. 시간을 거꾸로 돌려 보면 어떨까요?", sol="날마다 처음부터 묶음을 다시 세면 20000일 × 20000개라 느려요.|<b>거꾸로</b> 생각해요. 마지막 날에 남은 다리만으로 묶음을 만들고, 끊어진 다리를 뒤에서부터 하나씩 다시 이어요. 두 섬이 다른 묶음이면 합치면서 묶음의 수를 1 줄여요.|두 묶음을 합치고 같은 묶음인지 알아보는 일은 서로소 집합(유니온 파인드)으로 빠르게 할 수 있어요. 다리를 다시 잇기 <b>전</b>의 수를 더해요.",
 top="""int p[20001], cnt;
int root(int x) {
    while (p[x] != x) {
        p[x] = p[p[x]];
        x = p[x];
    }
    return x;
}
void join(int a, int b) {
    a = root(a);
    b = root(b);
    if (a == b) return;
    p[a] = b;
    cnt--;
}
""",
 cpp="""int n, m, q;
cin >> n >> m >> q;
vector<int> a(m + 1), b(m + 1), c(q), cut(m + 1, 0);
for (int i = 1; i <= m; i++) cin >> a[i] >> b[i];
for (int i = 0; i < q; i++) {
    cin >> c[i];
    cut[c[i]] = 1;
}
for (int i = 1; i <= n; i++) p[i] = i;
cnt = n;
int ans = 0;
for (int i = 1; i <= m; i++)
    if (!cut[i]) join(a[i], b[i]);
for (int i = q - 1; i >= 0; i--) {
    ans += cnt;
    join(a[c[i]], b[c[i]]);
}
cout << ans << endl;""",
 py="""import sys
input = sys.stdin.readline

n, m, q = map(int, input().split())
e = [None] + [tuple(map(int, input().split())) for _ in range(m)]
c = list(map(int, input().split()))
cut = set(c)
p = list(range(n + 1))
cnt = n

def root(x):
    while p[x] != x:
        p[x] = p[p[x]]
        x = p[x]
    return x

def join(i):
    global cnt
    a, b = root(e[i][0]), root(e[i][1])
    if a != b:
        p[a] = b
        cnt -= 1

for i in range(1, m + 1):
    if i not in cut:
        join(i)
ans = 0
for i in reversed(c):
    ans += cnt
    join(i)
print(ans)""")
def _f(s):
    t = s.split()[1]; d = {}
    for i, c in enumerate(t):
        e = {}
        for x in "RGB" if c == "?" else c:
            o = sum(v for (y, _), v in d.items() if y != x) if i else 1; e[x, 1] = o % 10007; e[x, 2] = d.get((x, 1), 0)
        d = e
    return sum(d.values()) % 10007
def _b(s): t = s.split()[1]; return sum(all(a == "?" or a == b for a, b in zip(t, p)) and not any(p[i] == p[i + 1] == p[i + 2] for i in range(len(p) - 2)) for p in itertools.product("RGB", repeat=len(t))) % 10007
_tl = lambda n, p: f"{n}\n" + "".join("?" if R.random() < p else R.choice("RGB") for _ in range(n))
prob((2, "F"), n="세 칸 연속 금지", t="동적 계획법", f=_f, b=_b, g=lambda: _tl(ri(1, 7), R.choice([.3, .6, .9])),
 v=lambda s: (lambda n, t: (1 <= n <= 1000 and len(t) == n and set(t) <= set("RGB?"), n <= 8, set(t) == {"?"}, True))(int(s.split()[0]), s.split()[1]),
 q="<p>한 줄로 놓인 타일 N개를 빨강(<code>R</code>), 초록(<code>G</code>), 파랑(<code>B</code>) 가운데 하나로 칠해요. <b>같은 색이 세 칸 이상 이어지면 안 돼요.</b> 두 칸까지는 이어져도 괜찮아요.</p><p>몇몇 타일은 이미 칠해져 있어요. 남은 타일을 칠하는 방법의 수를 <b>10007로 나눈 나머지</b>를 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 타일의 수 N이 주어져요.", "둘째 줄에 타일의 모습이 공백 없이 주어져요. <code>R</code>, <code>G</code>, <code>B</code>는 이미 칠한 색이고, <code>?</code>는 아직 칠하지 않은 타일이에요."], o="칠하는 방법의 수를 10007로 나눈 나머지를 출력해요. 방법이 없으면 0을 출력해요.", lim=["1 ≤ N ≤ 1000"],
 sub=[(20, "N ≤ 8", lambda: ["1\n?", "3\nRRR", "5\nR??R?", "8\n????????", _tl(8, .6), _tl(7, .8)]), (30, "모든 타일이 ?예요.", lambda: ["2\n??", "9\n?????????", "100\n" + "?" * 100, "1000\n" + "?" * 1000]), (50, "추가 조건이 없어요.", lambda: [_tl(20, .7), _tl(100, .9), _tl(1000, .97), _tl(999, .95), "1000\nRR?" + "?" * 994 + "?BB", "12\nGG?GG?BB?BB?"])],
 ex=[("4\nR??R", "가운데 두 칸을 칠하는 9가지 가운데 RR은 R이 네 칸 이어져서 안 돼요. RG, GR 같은 나머지는 모두 괜찮아요."), ("5\nBBB??", "이미 파랑이 세 칸 이어져 있어요.")],
 hint="i번째 타일까지 칠했을 때, 다음 타일을 칠하려면 마지막 색과 그 색이 몇 칸 이어졌는지만 알면 돼요.", sol="`d[색][이어진 수]`를 지금까지 칠한 타일의 마지막 색과 이어진 칸 수(1이나 2)마다 방법의 수로 두어요.|다음 타일을 색 c로 칠할 때, 마지막 색이 c가 <b>아니었던</b> 모든 방법은 `d[c][1]`로 모여요. 마지막 색이 c이고 한 칸 이어졌던 방법은 `d[c][2]`가 돼요. 이미 두 칸 이어졌으면 c로 칠할 수 없어요.|타일이 이미 칠해져 있으면 그 색만 계산하고 다른 색은 0으로 두어요. 수가 아주 커지니 더할 때마다 10007로 나눈 나머지를 구해요.",
 cpp="""int n;
string s, name = "RGB";
cin >> n >> s;
int d[3][3] = {{0}};
for (int i = 0; i < n; i++) {
    int e[3][3] = {{0}};
    for (int c = 0; c < 3; c++) {
        if (s[i] != '?' && s[i] != name[c]) continue;
        int other = 0;
        for (int x = 0; x < 3; x++)
            if (x != c) other += d[x][1] + d[x][2];
        e[c][1] = i == 0 ? 1 : other % 10007;
        e[c][2] = d[c][1];
    }
    for (int c = 0; c < 3; c++)
        for (int k = 1; k < 3; k++) d[c][k] = e[c][k];
}
int ans = 0;
for (int c = 0; c < 3; c++) ans += d[c][1] + d[c][2];
cout << ans % 10007 << endl;""",
 py="""n = int(input())
s = input()
d = [[0, 0, 0] for _ in range(3)]
for i in range(n):
    e = [[0, 0, 0] for _ in range(3)]
    for c in range(3):
        if s[i] != "?" and s[i] != "RGB"[c]:
            continue
        other = sum(d[x][1] + d[x][2] for x in range(3) if x != c)
        e[c][1] = 1 if i == 0 else other % 10007
        e[c][2] = d[c][1]
    d = e
print(sum(x[1] + x[2] for x in d) % 10007)""")
def _rd(s): n, m, a, b, c, *l = ints(s); return n, m, (a, b, c), list(zip(l[::3], l[1::3], l[2::3]))
def _f(s):
    n, m, st, e = _rd(s); g = [[] for _ in range(n + 1)]; T = [0] * (n + 1)
    for a, b, w in e: g[a].append((b, w)); g[b].append((a, w))
    for x in st:
        d = [10 ** 9] * (n + 1); d[x] = 0; q = [(0, x)]
        while q:
            t, u = heapq.heappop(q)
            if t > d[u]: continue
            for v, w in g[u]:
                if t + w < d[v]: d[v] = t + w; heapq.heappush(q, (t + w, v))
        T = [p + r for p, r in zip(T, d)]
    i = min(range(1, n + 1), key=lambda i: (T[i], i)); return f"{i} {T[i]}"
def _b(s):
    n, m, st, e = _rd(s); d = [[0 if i == j else 10 ** 9 for j in range(n + 1)] for i in range(n + 1)]
    for a, b, w in e: d[a][b] = min(d[a][b], w); d[b][a] = min(d[b][a], w)
    for k in range(1, n + 1):
        for i in range(1, n + 1):
            for j in range(1, n + 1): d[i][j] = min(d[i][j], d[i][k] + d[k][j])
    t, i = min((sum(d[x][i] for x in st), i) for i in range(1, n + 1)); return f"{i} {t}"
def _rn(n, m, hi, far=False): e = web(n, m, lambda: ri(1, hi)); return f"{n} {m}\n{J(R.sample(range(1, n + 1), 3))}\n{rows(e)}"
def _v(s):
    n, m, st, e = _rd(s); p = list(range(n + 1))
    for a, b, _ in e: p[root(p, a)] = root(p, b)
    return (3 <= n <= 1000 and n - 1 <= m <= 5000 and len(e) == m and all(1 <= a <= n and 1 <= b <= n and a != b and 1 <= w <= 1000 for a, b, w in e) and len(set(st)) == 3 and all(1 <= x <= n for x in st) and len({root(p, i) for i in range(1, n + 1)}) == 1, all(w == 1 for *_, w in e), n <= 50, True)
prob((2, "G"), n="세 친구가 만날 마을", t="다익스트라", f=_f, b=_b, g=lambda: (lambda n: _rn(n, ri(n - 1, n + 4), 9))(ri(3, 7)), v=_v,
 q="<p>마을 N개와 양쪽으로 다닐 수 있는 도로 M개가 있어요. 세 친구가 서로 다른 마을 A, B, C에 살아요. 한 마을에서 만나려고 하는데, 친구가 사는 마을에서 만나도 돼요.</p><p>세 친구가 <b>움직이는 거리의 합</b>이 가장 작은 마을을 찾는 프로그램을 작성해 주세요. 그런 마을이 여럿이면 번호가 가장 작은 마을을 골라요.</p>",
 i=["첫째 줄에 마을의 수 N과 도로의 수 M이 공백으로 나뉘어 주어져요.", "둘째 줄에 세 친구가 사는 마을 A, B, C가 공백으로 나뉘어 주어져요.", "셋째 줄부터 M줄에 도로가 잇는 두 마을의 번호와 도로의 길이가 공백으로 나뉘어 주어져요."], o="만날 마을의 번호와 거리의 합을 공백으로 나누어 출력해요.", lim=["3 ≤ N ≤ 1000", "N - 1 ≤ M ≤ 5000", "1 ≤ 도로의 길이 ≤ 1000", "모든 마을은 도로로 이어져 있어요. 두 마을을 잇는 도로가 여러 개 있을 수 있어요."],
 sub=[(20, "도로의 길이는 모두 1이에요.", lambda: ["3 2\n1 2 3\n1 2 1\n2 3 1", _rn(10, 12, 1), _rn(1000, 1200, 1), _rn(1000, 5000, 1)]), (30, "N ≤ 50", lambda: ["3 3\n3 1 2\n1 2 5\n2 3 5\n1 3 100", _rn(10, 15, 20), _rn(50, 60, 1000), _rn(50, 300, 1000)]), (50, "추가 조건이 없어요.", lambda: [_rn(300, 500, 1000), _rn(1000, 999, 1000), _rn(1000, 5000, 1000), _rn(1000, 1500, 1000)])],
 ex=[("5 5\n1 3 5\n1 2 4\n2 3 3\n2 4 1\n4 5 2\n3 5 9", "2번 마을에서 만나면 4 + 3 + 3 = 10이에요."), ("3 2\n1 2 3\n1 2 1\n2 3 1", "2번 마을은 친구가 사는 마을이지만 만나도 돼요.")],
 hint="만날 마을을 하나 정해 세 친구에게서 거리를 재는 대신, 친구가 사는 마을에서 다른 모든 마을까지의 거리를 한꺼번에 구해 보세요.", sol="도로는 양쪽으로 다닐 수 있으니, 친구가 사는 마을에서 어떤 마을까지의 거리를 알면 돼요. A, B, C에서 한 번씩 <b>세 번만</b> 다익스트라 알고리즘을 쓰면 모든 마을까지의 거리를 구할 수 있어요.|마을마다 세 거리를 더해 가장 작은 것을 찾아요. 번호가 작은 마을부터 보면서 더 작을 때만 바꾸면 값이 같을 때 번호가 작은 마을이 남아요.|우선순위 큐에서 꺼낸 거리가 이미 적어 둔 거리보다 크면 오래된 것이니 건너뛰어요. 모든 마을에서 한 번씩 1000번 구하면 느려요.",
 cpp="""int n, m, s[3];
cin >> n >> m >> s[0] >> s[1] >> s[2];
vector<vector<pair<int, int> > > g(n + 1);
while (m--) {
    int a, b, w;
    cin >> a >> b >> w;
    g[a].push_back(make_pair(b, w));
    g[b].push_back(make_pair(a, w));
}
vector<int> total(n + 1, 0);
for (int k = 0; k < 3; k++) {
    vector<int> d(n + 1, 1000000000);
    priority_queue<pair<int, int> > q;
    d[s[k]] = 0;
    q.push(make_pair(0, s[k]));
    while (!q.empty()) {
        int t = -q.top().first, x = q.top().second;
        q.pop();
        if (t > d[x]) continue;
        for (int i = 0; i < (int)g[x].size(); i++) {
            int y = g[x][i].first, w = t + g[x][i].second;
            if (w >= d[y]) continue;
            d[y] = w;
            q.push(make_pair(-w, y));
        }
    }
    for (int i = 1; i <= n; i++) total[i] += d[i];
}
int best = 1;
for (int i = 2; i <= n; i++)
    if (total[i] < total[best]) best = i;
cout << best << " " << total[best] << endl;""",
 py="""import heapq
import sys
input = sys.stdin.readline

n, m = map(int, input().split())
start = list(map(int, input().split()))
g = [[] for _ in range(n + 1)]
for _ in range(m):
    a, b, w = map(int, input().split())
    g[a].append((b, w))
    g[b].append((a, w))
total = [0] * (n + 1)
for s in start:
    d = [10 ** 9] * (n + 1)
    d[s] = 0
    q = [(0, s)]
    while q:
        t, x = heapq.heappop(q)
        if t > d[x]:
            continue
        for y, w in g[x]:
            if t + w < d[y]:
                d[y] = t + w
                heapq.heappush(q, (t + w, y))
    for i in range(1, n + 1):
        total[i] += d[i]
best = 1
for i in range(2, n + 1):
    if total[i] < total[best]:
        best = i
print(best, total[best])""")

# ---- 3회
_f = lambda s: (lambda t, p, a, q, b, c: min(c, a + max(0, _ce(t - p, q)) * b))(*ints(s))
def _b(s):
    t, p, a, q, b, c = ints(s); m = a; t -= p
    while t > 0: m += b; t -= q
    return min(m, c)
prob((3, "A"), n="주차 요금", t="수식과 조건", f=_f, b=_b, g=lambda: (lambda a: J([ri(1, 60), ri(1, 30), a, ri(1, 12), ri(1, 9), ri(a, a + 40)]))(ri(1, 20)),
 v=lambda s: (lambda t, p, a, q, b, c: (min(t, p, a, q, b, c) >= 1 and max(t, p, q) <= 1440 and max(a, b, c) <= 100000 and a <= c, t <= p, a + max(0, _ce(t - p, q)) * b <= c, True))(*ints(s)),
 q="<p>주차장의 요금은 이렇게 정해요.</p><ul><li>처음 P분까지는 기본요금 A원이에요.</li><li>P분이 넘으면 넘은 시간 <b>Q분마다</b> B원을 더 내요. 넘은 시간이 Q분으로 딱 나누어떨어지지 않으면, <b>남는 시간도 Q분으로 쳐요</b>.</li><li>요금이 아무리 많아져도 하루 최대 요금 C원까지만 내요.</li></ul><p>T분 동안 주차했을 때 내야 할 요금을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 T, P, A, Q, B, C가 공백으로 나뉘어 주어져요."], o="내야 할 요금을 출력해요.", lim=["1 ≤ T, P, Q ≤ 1440", "1 ≤ A ≤ C ≤ 100000", "1 ≤ B ≤ 100000"],
 sub=[(20, "T ≤ P", lambda: ["30 30 1000 10 500 20000", "1 60 2000 15 700 2000", "1440 1440 5 1 1 5"]), (40, "더해서 나온 요금이 C원을 넘지 않아요.", lambda: ["45 30 1000 10 500 20000", "50 30 1000 10 500 20000", "31 30 1000 10 500 20000", "1440 60 3000 30 1000 50000", "29 30 700 10 500 700", "1440 1 1 1 1 1440"]), (40, "추가 조건이 없어요.", lambda: ["600 30 1000 10 500 15000", "1440 1 1 1 100000 100000", "61 60 1000 1440 5000 5500", "100 30 1000 7 300 4000", "101 30 1000 7 300 4300", "100 30 1000 7 300 3999"])],
 ex=[("45 30 1000 10 500 20000", "15분이 넘어서 10분씩 두 번으로 쳐요. 1000 + 500 × 2 = 2000원이에요."), ("600 30 1000 10 500 15000", "더하면 29500원이지만 최대 요금인 15000원만 내요.")],
 hint="넘은 시간을 Q로 나누어 올림해야 해요. T가 P보다 작을 때도 조심하세요.", sol="T가 P 이하이면 A원이에요. 넘었으면 넘은 시간 T - P를 Q로 나누어 <b>올림</b>한 횟수만큼 B원을 더해요. 정수로 올림하려면 `(T - P + Q - 1) / Q`로 계산해요.|마지막에 C원보다 크면 C원으로 바꿔요. 요금은 많아야 1440 × 100000 + 100000원이라 int에 담을 수 있어요.",
 cpp="""int t, p, a, q, b, c;
cin >> t >> p >> a >> q >> b >> c;
int ans = a;
if (t > p) ans += (t - p + q - 1) / q * b;
cout << min(ans, c) << endl;""",
 py="""t, p, a, q, b, c = map(int, input().split())
ans = a
if t > p:
    ans += (t - p + q - 1) // q * b
print(min(ans, c))""")
def _bi(s): n, k, *l = ints(s); return n, k, [l[i * n:i * n + n] for i in range(n)], l[n * n:]
def _f(s):
    n, k, b, c = _bi(s); at = {b[i][j]: (i, j) for i in range(n) for j in range(n)}; r, w = [0] * n, [0] * n; x = y = z = 0
    for t, v in enumerate(c, 1):
        i, j = at[v]; r[i] += 1; w[j] += 1; z += (r[i] == n) + (w[j] == n)
        if i == j: x += 1; z += x == n
        if i + j == n - 1: y += 1; z += y == n
        if z >= k: return t
def _b(s):
    n, k, b, c = _bi(s); L = b + [list(x) for x in zip(*b)] + [[b[i][i] for i in range(n)], [b[i][n - 1 - i] for i in range(n)]]
    return next(t for t in range(1, n * n + 1) if sum(set(l) <= set(c[:t]) for l in L) >= k)
def _bn(n, k): b = R.sample(range(1, n * n + 1), n * n); return f"{n} {k}\n{rows(b[i * n:i * n + n] for i in range(n))}\n{J(R.sample(b, n * n))}"
prob((3, "B"), n="빙고를 외치는 순간", t="이차원 배열", f=_f, b=_b, g=lambda: (lambda n: _bn(n, ri(1, 2 * n + 2)))(ri(2, 4)),
 v=lambda s: (lambda n, k, b, c: (2 <= n <= 50 and 1 <= k <= 2 * n + 2 and sorted(sum(b, [])) == sorted(c) == list(range(1, n * n + 1)), n == 3, k == 1, True))(*_bi(s)),
 q="<p>N줄 N칸 빙고 판에 1부터 N × N까지의 수가 하나씩 적혀 있어요. 사회자가 수를 하나씩 부르면 그 수를 지워요.</p><p>가로 N줄, 세로 N줄, 대각선 2줄 가운데 <b>N칸이 모두 지워진 줄</b>이 K줄 이상이 되는 순간 빙고를 외쳐요. 사회자가 수를 몇 개 불렀을 때 빙고를 외치는지 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 N과 K가 공백으로 나뉘어 주어져요.", "둘째 줄부터 N줄에 빙고 판의 수가 공백으로 나뉘어 주어져요.", "그다음 줄에 사회자가 부르는 수 N × N개가 차례로 공백으로 나뉘어 주어져요."], o="빙고를 외칠 때까지 부른 수의 개수를 출력해요.", lim=["2 ≤ N ≤ 50", "1 ≤ K ≤ 2 × N + 2", "빙고 판과 부르는 수에는 1부터 N × N까지의 수가 꼭 한 번씩 나와요."],
 sub=[(30, "N = 3", lambda: ["3 1\n1 2 3\n4 5 6\n7 8 9\n1 5 9 2 3 4 6 7 8", _bn(3, 1), _bn(3, 2), _bn(3, 3), _bn(3, 8)]), (30, "K = 1", lambda: [_bn(2, 1), _bn(5, 1), _bn(10, 1), _bn(50, 1)]), (40, "추가 조건이 없어요.", lambda: [_bn(5, 3), _bn(4, 10), _bn(20, 5), _bn(49, 30), _bn(50, 60), _bn(50, 102)])],
 ex=[("3 2\n1 2 3\n4 5 6\n7 8 9\n1 2 4 5 3 7 9 6 8", "3을 불렀을 때 첫째 가로줄이 완성되고, 7을 불렀을 때 첫째 세로줄과 대각선이 한꺼번에 완성돼요."), ("2 1\n1 2\n3 4\n4 1 2 3", "2 × 2 판에서는 어느 두 칸을 지워도 한 줄이 돼요.")],
 hint="수를 부를 때마다 판을 모두 살펴보지 않아도 돼요. 그 수가 있는 줄만 달라져요.", sol="먼저 수마다 판의 어디에 있는지 적어 두어요. 그러면 부른 수의 자리를 바로 찾을 수 있어요.|가로줄, 세로줄, 두 대각선마다 <b>지워진 칸의 수</b>를 세어 두어요. 수를 부르면 그 수가 있는 줄의 수만 1씩 늘리고, 어느 줄이 N이 되면 완성된 줄의 수를 1 늘려요.|한 번에 여러 줄이 완성될 수 있으니 `K와 같은지`가 아니라 `K 이상인지`를 살펴봐야 해요. 홀수 판의 한가운데는 두 대각선에 모두 들어 있어요.",
 cpp="""int n, k;
cin >> n >> k;
vector<int> row(n * n + 1), col(n * n + 1), r(n, 0), c(n, 0);
for (int i = 0; i < n; i++)
    for (int j = 0; j < n; j++) {
        int x;
        cin >> x;
        row[x] = i;
        col[x] = j;
    }
int a = 0, b = 0, line = 0, ans = 0;
for (int t = 1; t <= n * n; t++) {
    int x;
    cin >> x;
    int i = row[x], j = col[x];
    if (++r[i] == n) line++;
    if (++c[j] == n) line++;
    if (i == j && ++a == n) line++;
    if (i + j == n - 1 && ++b == n) line++;
    if (line >= k && ans == 0) ans = t;
}
cout << ans << endl;""",
 py="""n, k = map(int, input().split())
at = {}
for i in range(n):
    for j, x in enumerate(map(int, input().split())):
        at[x] = (i, j)
r = [0] * n
c = [0] * n
a = b = line = 0
for t, x in enumerate(map(int, input().split()), 1):
    i, j = at[x]
    r[i] += 1
    c[j] += 1
    line += (r[i] == n) + (c[j] == n)
    if i == j:
        a += 1
        line += a == n
    if i + j == n - 1:
        b += 1
        line += b == n
    if line >= k:
        print(t)
        break""")
def _f(s): n, *a = ints(s); return sum(max(0, y - x) for x, y in zip([0] + a, a))
def _b(s):      # 가장 낮은 높이까지 한꺼번에 쌓고 나누어 센다
    def go(a, h):
        if not a: return 0
        m = min(a); out = m - h; p = []
        for x in a + [m]:
            if x == m: out += go(p, m); p = []
            else: p.append(x)
        return out
    return go(ints(s)[1:], 0)
_ca = lambda n, a, b: f"{n}\n{J(arr(n, a, b))}"
def _cw(n, step, top): x = 0; o = []; [o.append(x := min(top, max(0, x + ri(-step, step)))) for _ in range(n)]; return f"{n}\n{J(o)}"
prob((3, "C"), n="모래성 쌓기", t="그리디", f=_f, b=_b, g=lambda: _ca(ri(1, 8), 0, 5),
 v=lambda s: (lambda n, *a: (1 <= n <= 10000 and len(a) == n and 0 <= min(a) and max(a) <= 10000, max(a) <= 1, n <= 100 and max(a) <= 100, True))(*ints(s)),
 q="<p>바닷가에 한 줄로 N칸이 있고, 처음에는 모든 칸의 높이가 0이에요. 한 번 일할 때마다 <b>이어져 있는 칸</b>을 몇 개든 골라, 고른 칸의 높이를 모두 1씩 올릴 수 있어요. 한 칸만 골라도 돼요.</p><p>칸마다 만들고 싶은 높이가 정해져 있어요. 모든 칸을 정해진 높이로 만들려면 적어도 몇 번 일해야 하는지 구하는 프로그램을 작성해 주세요. 한 번 쌓은 모래는 낮출 수 없어요.</p>",
 i=["첫째 줄에 칸의 수 N이 주어져요.", "둘째 줄에 만들고 싶은 높이 N개가 공백으로 나뉘어 주어져요."], o="일하는 횟수의 최솟값을 출력해요.", lim=["1 ≤ N ≤ 10000", "0 ≤ 높이 ≤ 10000"],
 sub=[(20, "높이는 모두 0이나 1이에요.", lambda: ["1\n0", "5\n1 0 1 1 0", "4\n1 1 1 1", _ca(100, 0, 1), _ca(10000, 0, 1)]), (30, "N ≤ 100이고, 높이는 모두 100 이하예요.", lambda: ["1\n100", "5\n1 2 3 2 1", "5\n3 1 3 1 3", _ca(100, 0, 100), _cw(100, 5, 100)]), (50, "추가 조건이 없어요.", lambda: [_ca(1000, 0, 10000), _ca(10000, 0, 10000), _cw(10000, 50, 10000), "10000\n" + J([10000, 0] * 5000), "3\n10000 9999 10000"])],
 ex=[("5\n2 3 1 0 2", "첫째부터 셋째 칸까지 1번, 첫째와 둘째 칸에 1번, 둘째 칸에 1번, 다섯째 칸에 2번으로 모두 5번이에요."), ("4\n3 3 3 3", "네 칸을 한꺼번에 세 번 쌓아요.")],
 hint="왼쪽부터 볼 때, 바로 왼쪽 칸보다 낮거나 같은 칸은 따로 일하지 않아도 될까요?", sol="왼쪽 칸을 쌓을 때 고른 구간을 오른쪽으로 늘이면, 바로 오른쪽 칸은 <b>왼쪽 칸의 높이만큼은 공짜로</b> 쌓을 수 있어요. 그래서 왼쪽 칸보다 높은 만큼만 새로 일하면 돼요.|거꾸로, 왼쪽 칸보다 높은 만큼은 이 칸에서 시작하는 구간이 꼭 필요하니 더 줄일 수 없어요.|답은 칸마다 max(0, 이 칸의 높이 − 바로 왼쪽 칸의 높이)를 모두 더한 값이에요. 맨 왼쪽 칸의 왼쪽은 높이 0으로 봐요. 한 층씩 직접 세면 10000 × 10000번이라 느려요.",
 cpp="""int n, before = 0, ans = 0;
cin >> n;
for (int i = 0; i < n; i++) {
    int x;
    cin >> x;
    if (x > before) ans += x - before;
    before = x;
}
cout << ans << endl;""",
 py="""n = int(input())
before = 0
ans = 0
for x in map(int, input().split()):
    if x > before:
        ans += x - before
    before = x
print(ans)""")
_MV = [m for v in (1, 9) for m in [(v, 0, 0, 0), (0, v, 0, 0), (0, 0, v, 0), (0, 0, 0, v), (v, v, 0, 0), (0, v, v, 0), (0, 0, v, v)]]
_NX = {}
def _nx(s):
    if s not in _NX: _NX[s] = ["".join(str((int(c) + d) % 10) for c, d in zip(s, m)) for m in _MV]
    return _NX[s]
def _lk(s): l = s.split(); return l[0], l[1], int(l[2]), l[3:]
def _f(s):
    a, b, _, x = _lk(s); d = {a: 0}; q = [a]; x = set(x)
    for u in q:
        if u == b: return d[u]
        for v in _nx(u):
            if v not in d and v not in x: d[v] = d[u] + 1; q.append(v)
    return -1
def _b(s):      # 양쪽에서 한 걸음씩 넓혀 만나는 풀이
    a, b, _, x = _lk(s); x = set(x); A, B, FA, FB = {a}, {b}, {a}, {b}; c = 0
    while True:
        if A & B: return c
        if len(FA) > len(FB): A, B, FA, FB = B, A, FB, FA
        FA = {v for u in FA for v in _nx(u)} - x - A; A |= FA; c += 1
        if not FA: return -1
def _lg(k, near=False, seal=False):
    a = f"{ri(0, 9999):04}"; b = "".join(str((int(c) + ri(-1, 1)) % 10) for c in a) if near else f"{ri(0, 9999):04}"; pool = _nx(b) if seal else sum(map(_nx, _nx(a)), []) if near else [f"{i:04}" for i in range(10000)]; pool = sorted(set(pool) - {a, b}); x = R.sample(pool, min(k, len(pool)))
    if a == b: return _lg(k, near, seal)
    return "\n".join([f"{a} {b}", str(len(x))] + x)
def _lh(k, lo):
    while True:
        s = _lg(k)
        if P[3, "D"]["f"](s) >= lo: return s
prob((3, "D"), n="번호 자물쇠", t="너비 우선 탐색", f=_f, b=_b, g=lambda: _lg(ri(0, 60), True, R.random() < .03) if R.random() < .97 else _lg(14, True, True),
 v=lambda s: (lambda a, b, k, x: (all(re.fullmatch(r"\d{4}", y) for y in [a, b, *x]) and a != b and 0 <= k <= 5000 and len(x) == k == len(set(x)) and not {a, b} & set(x), k == 0 and a[:3] == b[:3], k == 0, True))(*_lk(s)),
 q="<p>네 자리 번호 자물쇠가 있어요. 자리마다 0부터 9까지의 숫자가 둥글게 적혀 있어서, 9 다음은 0이고 0 앞은 9예요.</p><p>한 번 움직일 때는 <b>한 자리</b> 또는 <b>이웃한 두 자리</b>를 골라 한 칸 돌려요. 두 자리를 고르면 둘 다 같은 방향으로 한 칸씩 돌아가요. 예를 들어 1290에서 뒤의 두 자리를 함께 올리면 1201이 돼요.</p><p>자물쇠가 <b>막힌 번호</b>가 되면 고장 나서 더 움직일 수 없어요. 처음 번호에서 여는 번호까지 가려면 적어도 몇 번 움직여야 하는지 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 처음 번호와 여는 번호가 공백으로 나뉘어 주어져요.", "둘째 줄에 막힌 번호의 수 K가 주어져요.", "셋째 줄부터 K줄에 막힌 번호가 한 줄에 하나씩 주어져요."], o="움직이는 횟수의 최솟값을 출력해요. 열 수 없으면 -1을 출력해요.", lim=["모든 번호는 네 자리이고, 0으로 시작할 수 있어요.", "0 ≤ K ≤ 5000", "처음 번호와 여는 번호는 서로 다르고, 막힌 번호가 아니에요. 막힌 번호는 모두 달라요."],
 sub=[(20, "막힌 번호가 없고, 앞의 세 자리는 이미 맞아요.", lambda: ["1230 1235\n0", "0001 0009\n0", "9990 9999\n0", "5555 5558\n0"]), (30, "막힌 번호가 없어요.", lambda: ["0000 1111\n0", "0000 5555\n0", "1234 8905\n0", "9091 0909\n0", _lg(0)]), (50, "추가 조건이 없어요.", lambda: [_lg(300), _lh(4500, 9), _lh(4000, 8), _lh(5000, 9), _lg(14, seal=True), _lh(5000, 11)])],
 ex=[("0000 1100\n1\n1100".replace("\n1\n1100", "\n1\n1000"), "앞의 두 자리를 함께 올리면 한 번에 열려요."), ("0090 0102\n0", "가운데 두 자리를 함께 올리면 0100이 되고, 마지막 자리를 두 번 올리면 0102가 돼요.")],
 hint="번호 하나하나를 점이라고 생각해 보세요. 점은 모두 몇 개이고, 한 점에서 갈 수 있는 점은 몇 개인가요?", sol="0000부터 9999까지 번호 10000개를 점으로 보고, 한 번에 갈 수 있는 번호끼리 선으로 이어요. 한 자리를 고르는 방법 4가지와 이웃한 두 자리를 고르는 방법 3가지에 방향이 두 가지이니, 한 점에서 14곳으로 갈 수 있어요.|처음 번호에서 너비 우선 탐색을 하면 여는 번호까지의 가장 적은 횟수를 구할 수 있어요. 막힌 번호는 처음부터 이미 들른 것으로 표시해 두면 들어가지 않아요.|문자열로 읽은 번호는 수로 바꾸어 계산하고, 자리마다 떼어 내 올리거나 내려요.",
 top="""int d[10000], p[5] = {1000, 100, 10, 1, 0};
int turn(int x, int i, int v) {
    int c = x / p[i] % 10;
    return x + ((c + v) % 10 - c) * p[i];
}
""",
 cpp="""int s, e, k;
cin >> s >> e >> k;
while (k--) {
    int x;
    cin >> x;
    d[x] = -1;
}
queue<int> q;
q.push(s);
d[s] = 1;
while (!q.empty() && d[e] == 0) {
    int x = q.front();
    q.pop();
    for (int i = 0; i < 4; i++)
        for (int v = 1; v < 10; v += 8) {
            int y = turn(x, i, v);
            for (int t = 0; t < 2; t++) {
                if (d[y] == 0) {
                    d[y] = d[x] + 1;
                    q.push(y);
                }
                if (i < 3) y = turn(y, i + 1, v);
            }
        }
}
cout << (d[e] > 0 ? d[e] - 1 : -1) << endl;""",
 py="""from collections import deque

s, e = map(int, input().split())
d = [0] * 10000
for _ in range(int(input())):
    d[int(input())] = -1
p = [1000, 100, 10, 1]
# up[c], down[c]: 숫자 c를 올리거나 내릴 때 달라지는 크기
up = [1] * 9 + [-9]
down = [9] + [-1] * 9
q = deque([s])
d[s] = 1
while q and d[e] == 0:
    x = q.popleft()
    for t in (up, down):
        a, b, c, f = [t[x // k % 10] * k for k in p]
        for y in (x + a, x + b, x + c, x + f, x + a + b, x + b + c, x + c + f):
            if d[y] == 0:
                d[y] = d[x] + 1
                q.append(y)
print(d[e] - 1 if d[e] > 0 else -1)""")
def _gd(s): n, m, k, *l = ints(s); return n, m, k, [l[i * m:i * m + m] for i in range(n)]
def _f(s):
    n, m, k, g = _gd(s); best = 0
    for i in range(n):
        c = [0] * m
        for j in range(i, n):
            c = [x + y for x, y in zip(c, g[j])]; l = t = 0
            for r in range(m):
                t += c[r]
                while t > k: t -= c[l]; l += 1
                best = max(best, (r - l + 1) * (j - i + 1))
    return best
def _b(s): n, m, k, g = _gd(s); return max([(c - a) * (d - b) for a in range(n) for c in range(a + 1, n + 1) for b in range(m) for d in range(b + 1, m + 1) if sum(sum(x[b:d]) for x in g[a:c]) <= k], default=0)
_gg = lambda n, m, k, a, b: f"{n} {m} {k}\n{rows(arr(m, a, b) for _ in range(n))}"
prob((3, "E"), n="가장 넓은 꽃밭", t="누적 합과 투 포인터", f=_f, b=_b, g=lambda: _gg(ri(1, 4), ri(1, 4), ri(0, 25), 0, 9),
 v=lambda s: (lambda n, m, k, g: (1 <= n <= 70 and 1 <= m <= 70 and 0 <= k <= 1000000 and len(g) == n and all(len(x) == m and 0 <= min(x) and max(x) <= 100 for x in g), n == 1, n <= 15 and m <= 15, True))(*_gd(s)),
 q="<p>세로 N칸, 가로 M칸인 땅이 있어요. 칸마다 꽃밭으로 바꾸는 데 드는 값이 적혀 있어요. 가진 돈은 K원이에요.</p><p>땅에서 <b>직사각형 모양</b>으로 칸을 골라 모두 꽃밭으로 바꾸려고 해요. 고른 칸의 값을 모두 더해 K원을 넘지 않아야 해요. 가장 넓은 꽃밭은 몇 칸인지 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 N, M, K가 공백으로 나뉘어 주어져요.", "둘째 줄부터 N줄에 칸마다 드는 값 M개가 공백으로 나뉘어 주어져요."], o="가장 넓은 꽃밭의 칸 수를 출력해요. 한 칸도 바꿀 수 없으면 0을 출력해요.", lim=["1 ≤ N, M ≤ 70", "0 ≤ K ≤ 1000000", "0 ≤ 한 칸의 값 ≤ 100"],
 sub=[(20, "N = 1", lambda: ["1 1 5\n6", "1 6 10\n3 4 3 5 1 1", _gg(1, 70, 700, 1, 100), _gg(1, 70, 0, 0, 1), _gg(1, 69, 2000, 0, 100)]), (30, "N, M ≤ 15", lambda: ["3 3 0\n0 0 5\n0 0 5\n5 5 5", _gg(5, 7, 60, 0, 20), _gg(15, 15, 900, 0, 100), _gg(15, 12, 3, 1, 9)]), (50, "추가 조건이 없어요.", lambda: [_gg(70, 70, 15000, 0, 100), _gg(70, 70, 1000000, 100, 100), _gg(70, 60, 500, 1, 100), _gg(70, 70, 2500, 0, 3), _gg(50, 70, 100000, 40, 100)])],
 ex=[("3 4 10\n1 2 9 1\n2 1 9 1\n3 1 9 1", "왼쪽 세 줄 두 칸의 값을 더하면 10이라 6칸을 바꿀 수 있어요."), ("1 1 5\n6", "돈이 모자라 한 칸도 바꿀 수 없어요.")],
 hint="위쪽 줄과 아래쪽 줄을 먼저 정해 보세요. 그러면 세로 칸들을 하나로 더해 한 줄짜리 문제가 돼요.", sol="직사각형을 모두 살펴보면 70 × 70 × 70 × 70 / 4개, 곧 600만 개쯤이라 많아요.|<b>위쪽 줄과 아래쪽 줄을 정하면</b>, 그 사이의 값을 세로로 더해 M개짜리 한 줄로 만들 수 있어요. 아래쪽 줄을 하나씩 늘리면서 더하면 다시 더하지 않아도 돼요.|한 줄에서 합이 K를 넘지 않는 가장 긴 구간은 투 포인터로 찾아요. 값이 0 이상이라, 오른쪽 끝을 늘리다가 합이 K를 넘으면 왼쪽 끝을 당기면 돼요. 모두 70 × 70 / 2 × 140번쯤이면 끝나요.",
 top="""int g[70][70], c[70];
""",
 cpp="""int n, m, k, best = 0;
cin >> n >> m >> k;
for (int i = 0; i < n; i++)
    for (int j = 0; j < m; j++) cin >> g[i][j];
for (int top = 0; top < n; top++) {
    for (int j = 0; j < m; j++) c[j] = 0;
    for (int down = top; down < n; down++) {
        int l = 0, sum = 0;
        for (int r = 0; r < m; r++) {
            c[r] += g[down][r];
            sum += c[r];
            while (sum > k) sum -= c[l++];
            best = max(best, (r - l + 1) * (down - top + 1));
        }
    }
}
cout << best << endl;""",
 py="""n, m, k = map(int, input().split())
g = [list(map(int, input().split())) for _ in range(n)]
best = 0
for top in range(n):
    c = [0] * m
    for down in range(top, n):
        l = total = 0
        h = down - top + 1
        for r, x in enumerate(g[down]):
            c[r] += x
            total += c[r]
            while total > k:
                total -= c[l]
                l += 1
            if (r - l + 1) * h > best:
                best = (r - l + 1) * h
print(best)""")
def _ch(s): n, m, *l = ints(s); return n, m, l[:n], l[n:]
def _f(s):
    n, m, a, b = _ch(s); d = [0] * (m + 1)
    for i in range(n + 1):
        for j in range(m + 1):
            if i + j: d[j] = max(([d[j] + a[i - 1] * (i + j)] if i else []) + ([d[j - 1] + b[j - 1] * (i + j)] if j else []))
    return d[m]
def _b(s):
    n, m, a, b = _ch(s); best = 0
    for c in itertools.combinations(range(n + m), n):
        i = j = t = 0
        for k in range(n + m):
            if k in c: t += a[i] * (k + 1); i += 1
            else: t += b[j] * (k + 1); j += 1
        best = max(best, t)
    return best
_cs = lambda n, m, hi: f"{n} {m}\n{J(arr(n, 1, hi))}\n{J(arr(m, 1, hi))}"
prob((3, "F"), n="익을수록 비싼 치즈", t="동적 계획법", f=_f, b=_b, g=lambda: _cs(ri(1, 5), ri(1, 5), 9),
 v=lambda s: (lambda n, m, a, b: (1 <= n <= 200 and 1 <= m <= 200 and len(a) == n and len(b) == m and 1 <= min(a + b) and max(a + b) <= 100, n + m <= 12, m == 1, True))(*_ch(s)),
 q="<p>치즈 가게에 선반이 두 개 있어요. 첫째 선반에는 치즈 N개, 둘째 선반에는 치즈 M개가 앞에서부터 한 줄로 놓여 있어요. 하루에 치즈를 꼭 하나씩, <b>두 선반 가운데 한 곳의 맨 앞 치즈</b>를 꺼내 팔아요.</p><p>치즈는 익을수록 비싸져요. 맛 점수가 v인 치즈를 t일째에 팔면 <b>v × t</b>원을 받아요. N + M일 동안 치즈를 모두 팔 때 받는 돈의 최댓값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 N과 M이 공백으로 나뉘어 주어져요.", "둘째 줄에 첫째 선반의 맛 점수 N개가 앞에서부터 공백으로 나뉘어 주어져요.", "셋째 줄에 둘째 선반의 맛 점수 M개가 앞에서부터 공백으로 나뉘어 주어져요."], o="받는 돈의 최댓값을 출력해요.", lim=["1 ≤ N, M ≤ 200", "1 ≤ 맛 점수 ≤ 100"],
 sub=[(20, "N + M ≤ 12", lambda: ["1 1\n5 \n3".replace(" \n", "\n"), "2 2\n1 9\n8 1", _cs(6, 6, 100), _cs(5, 7, 10), _cs(9, 3, 100)]), (30, "M = 1", lambda: ["3 1\n5 1 5\n3", _cs(50, 1, 100), _cs(200, 1, 100), "200 1\n" + J(sorted(arr(200, 1, 100))) + "\n60"]), (50, "추가 조건이 없어요.", lambda: [_cs(30, 40, 100), _cs(200, 200, 100), _cs(199, 200, 5), _cs(200, 150, 100), "200 200\n" + J([1, 100] * 100) + "\n" + J([50] * 200)])],
 ex=[("2 2\n1 9\n8 2", "1, 8, 2, 9 차례로 팔면 1 + 16 + 6 + 36 = 59원이에요."), ("3 1\n5 1 5\n3", "5, 1, 3, 5 차례로 팔면 5 + 2 + 9 + 20 = 36원이에요.")],
 hint="첫째 선반에서 i개, 둘째 선반에서 j개를 팔았다면 오늘은 며칠째일까요?", sol="맨 앞의 두 치즈 가운데 맛 점수가 낮은 것부터 파는 방법은, 뒤에 놓인 비싼 치즈가 늦게 나올 수 있어서 틀려요.|`d[i][j]`를 첫째 선반에서 i개, 둘째 선반에서 j개를 팔고 받은 돈의 최댓값이라고 해요. 이때 마지막 치즈는 <b>i + j일째</b>에 팔았어요. 날짜를 따로 적지 않아도 되는 것이 중요해요.|마지막에 판 치즈는 첫째 선반의 i번째이거나 둘째 선반의 j번째예요. `d[i - 1][j] + a[i] × (i + j)`와 `d[i][j - 1] + b[j] × (i + j)` 가운데 큰 것이 `d[i][j]`예요. 칸은 40000개쯤이에요.",
 top="""int a[201], b[201], d[201][201];
""",
 cpp="""int n, m;
cin >> n >> m;
for (int i = 1; i <= n; i++) cin >> a[i];
for (int i = 1; i <= m; i++) cin >> b[i];
for (int i = 0; i <= n; i++)
    for (int j = 0; j <= m; j++) {
        if (i > 0) d[i][j] = max(d[i][j], d[i - 1][j] + a[i] * (i + j));
        if (j > 0) d[i][j] = max(d[i][j], d[i][j - 1] + b[j] * (i + j));
    }
cout << d[n][m] << endl;""",
 py="""n, m = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
d = [[0] * (m + 1) for _ in range(n + 1)]
for i in range(n + 1):
    for j in range(m + 1):
        if i > 0:
            d[i][j] = max(d[i][j], d[i - 1][j] + a[i - 1] * (i + j))
        if j > 0:
            d[i][j] = max(d[i][j], d[i][j - 1] + b[j - 1] * (i + j))
print(d[n][m])""")
def _pw(s): n, m, *l = ints(s); return n, m, l[:n], list(zip(l[n::3], l[n + 1::3], l[n + 2::3]))
def _f(s):
    n, m, g, e = _pw(s); p = list(range(n + 1)); t = 0
    for w, a, b in sorted([(w, a, b) for a, b, w in e] + [(w, 0, i) for i, w in enumerate(g, 1)]):
        a, b = root(p, a), root(p, b)
        if a != b: p[a] = b; t += w
    return t
def _b(s):      # 발전기를 세울 섬을 모두 골라 보고, 그 섬들에서 전깃줄을 싼 것부터 뻗는다
    n, m, g, e = _pw(s); best = 10 ** 9
    for z in range(1, 1 << n):
        on = {i + 1 for i in range(n) if z >> i & 1}; t = sum(g[i - 1] for i in on)
        while len(on) < n:
            c = min((w for a, b, w in e if (a in on) != (b in on)), default=None)
            if c is None: t = 10 ** 9; break
            a, b = next((a, b) for a, b, w in e if (a in on) != (b in on) and w == c); on |= {a, b}; t += c
        best = min(best, t)
    return best
def _pg(n, m, lo, hi, w): return "\n".join([f"{n} {m}", J(arr(n, lo, hi))] + [f"{J(R.sample(range(1, n + 1), 2))} {ri(1, w)}" for _ in range(m)])
prob((3, "G"), n="발전기와 전깃줄", t="최소 신장 트리", f=_f, b=_b, g=lambda: _pg(ri(2, 5), ri(1, 8), 1, 12, 9),
 v=lambda s: (lambda n, m, g, e: (2 <= n <= 1000 and 1 <= m <= 5000 and len(g) == n and 1 <= min(g) and max(g) <= 10000 and len(e) == m and all(1 <= a <= n and 1 <= b <= n and a != b and 1 <= w <= 10000 for a, b, w in e), n <= 8 and m <= 10, max(w for *_, w in e) <= min(g), True))(*_pw(s)),
 q="<p>섬 N개에 전기를 보내려고 해요. 섬에 전기가 들어오는 방법은 두 가지예요.</p><ul><li>그 섬에 <b>발전기</b>를 세워요. i번 섬에 세우는 값은 g<sub>i</sub>원이에요.</li><li>이미 전기가 들어오는 섬과 <b>전깃줄</b>로 이어요. 전깃줄을 놓을 수 있는 두 섬과 그 값이 M개 주어져요.</li></ul><p>모든 섬에 전기가 들어오게 할 때 드는 돈의 최솟값을 구하는 프로그램을 작성해 주세요. 발전기는 여러 개 세워도 돼요.</p>",
 i=["첫째 줄에 섬의 수 N과 전깃줄을 놓을 수 있는 곳의 수 M이 공백으로 나뉘어 주어져요.", "둘째 줄에 1번부터 N번까지 섬에 발전기를 세우는 값이 공백으로 나뉘어 주어져요.", "셋째 줄부터 M줄에 전깃줄로 이을 수 있는 두 섬의 번호와 그 값이 공백으로 나뉘어 주어져요."], o="드는 돈의 최솟값을 출력해요.", lim=["2 ≤ N ≤ 1000", "1 ≤ M ≤ 5000", "1 ≤ 발전기와 전깃줄의 값 ≤ 10000", "전깃줄만으로는 모든 섬을 이을 수 없을 수도 있어요."],
 sub=[(20, "N ≤ 8, M ≤ 10", lambda: ["2 1\n5 7\n1 2 3", "2 1\n5 7\n1 2 9", _pg(6, 8, 1, 50, 40), _pg(8, 10, 1, 100, 90), _pg(8, 10, 10, 30, 30)]), (30, "모든 전깃줄의 값은 어떤 발전기의 값보다도 비싸지 않아요.", lambda: [_pg(10, 12, 50, 99, 50), _pg(1000, 5000, 5000, 10000, 5000), _pg(1000, 600, 3000, 10000, 3000), _pg(500, 499, 100, 100, 100)]), (50, "추가 조건이 없어요.", lambda: [_pg(100, 300, 1, 1000, 1000), _pg(1000, 5000, 1, 10000, 10000), _pg(1000, 3000, 2000, 10000, 10000), _pg(1000, 1000, 1, 5000, 10000), _pg(1000, 5000, 1, 100, 10000)])],
 ex=[("4 4\n10 3 8 9\n1 2 4\n2 3 9\n3 4 2\n1 4 7", "2번 섬에 발전기를 세우고(3) 1번을 이어요(4). 1번과 4번(7), 4번과 3번(2)을 이으면 모두 16원이에요."), ("2 1\n5 7\n1 2 9", "전깃줄이 비싸서 두 섬에 모두 발전기를 세워요.")],
 hint="발전기를 세우는 것도 어딘가와 줄로 잇는 것처럼 생각할 수 있을까요? 섬이 하나 더 있다고 생각해 보세요.", sol="늘 전기가 들어오는 <b>0번 섬</b>이 하나 더 있다고 생각해요. i번 섬에 발전기를 세우는 것은 0번 섬과 i번 섬을 g<sub>i</sub>원짜리 전깃줄로 잇는 것과 같아요.|그러면 섬 N + 1개를 가장 적은 돈으로 모두 잇는 <b>최소 신장 트리</b> 문제가 돼요. 전깃줄을 싼 것부터 보면서, 두 섬이 아직 이어지지 않았으면 이어요(크루스칼 알고리즘).|두 섬이 이미 이어졌는지는 서로소 집합으로 알아봐요. 가장 싼 발전기 하나만 세우고 나머지를 전깃줄로 이으면 답보다 비쌀 수 있어요.",
 top="""int p[1001];
int root(int x) {
    while (p[x] != x) {
        p[x] = p[p[x]];
        x = p[x];
    }
    return x;
}
""",
 cpp="""int n, m;
cin >> n >> m;
vector<pair<int, pair<int, int> > > e;
for (int i = 1; i <= n; i++) {
    int w;
    cin >> w;
    e.push_back(make_pair(w, make_pair(0, i)));
    p[i] = i;
}
while (m--) {
    int a, b, w;
    cin >> a >> b >> w;
    e.push_back(make_pair(w, make_pair(a, b)));
}
sort(e.begin(), e.end());
int ans = 0;
for (int i = 0; i < (int)e.size(); i++) {
    int a = root(e[i].second.first), b = root(e[i].second.second);
    if (a == b) continue;
    p[a] = b;
    ans += e[i].first;
}
cout << ans << endl;""",
 py="""import sys
input = sys.stdin.readline

n, m = map(int, input().split())
e = [(w, 0, i) for i, w in enumerate(map(int, input().split()), 1)]
for _ in range(m):
    a, b, w = map(int, input().split())
    e.append((w, a, b))
e.sort()
p = list(range(n + 1))

def root(x):
    while p[x] != x:
        p[x] = p[p[x]]
        x = p[x]
    return x

ans = 0
for w, a, b in e:
    a, b = root(a), root(b)
    if a != b:
        p[a] = b
        ans += w
print(ans)""")

HEAD = "#include <iostream>\n#include <string>\n#include <vector>\n#include <queue>\n#include <algorithm>\n#include <cstdlib>\nusing namespace std;\n\n"
wrap = lambda s, top="": HEAD + (top + "\n" if top else "") + "int main() {\n" + "".join("    " + l + "\n" for l in s.split("\n")) + "    return 0;\n}\n"
PICK = {"e": "ABCD", "m": "CDEF", "h": "DEFG"}
_done = {}
plain = lambda s: s.replace("<code>", "").replace("</code>", "")
def one(i, j):
    if (i, j) not in _done:
        p = P[i, j]; R.seed(7000 + i * 100 + ord(j)); assert sum(s[0] for s in p["sub"]) == 100, (i, j)
        tick = lambda s: re.sub("`(.*?)`", lambda m: "<code>" + m[1].replace("<", "&lt;") + "</code>", s)
        subs = [{"p": a, "c": c, "d": [[x, str(p["f"](x))] for x in g()]} for a, c, g in p["sub"]]
        _done[i, j] = {"n": p["n"], "p": 100, "t": p["t"], "q": p["q"], "i": [plain(x) for x in p["i"]], "o": plain(p["o"]), "lim": p["lim"], "ex": [[a, str(p["f"](a)), w] for a, w in p["ex"]], "sub": subs, "h": tick(p["hint"]), "w": tick(p["sol"]), "cpp": wrap(p["cpp"], p.get("top", "")), "py": p["py"] + "\n"}
    return _done[i, j]
exam = lambda lv, i: [one(i, j) for j in PICK[lv]]
