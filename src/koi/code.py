"""2교시(코딩) 문제. 회마다 3문제(100점, 150점, 150점). 부분문제마다 채점 자료를 만들고, 답은 화면에 싣는 정답 코드와 따로 쓴 f로 구한다
sub: (점수, 조건, 채점 자료를 만드는 함수). 채점 자료는 회와 문제 번호로 씨앗을 정해 늘 똑같이 나온다"""
import itertools, random, re
P = {}
def prob(key, **k): P[key] = k
J = lambda a: " ".join(map(str, a))
R = random.Random()
ri = lambda a, b: R.randint(a, b)
arr = lambda n, a, b: [ri(a, b) for _ in range(n)]
ints = lambda s: list(map(int, s.split()))

# ---- 1회
def _f(s):
    n, k, *a = ints(s); return max(map(len, "".join("1" if x >= k else " " for x in a).split()), default=0)
prob((1, 1), n="비가 이어진 날", t="반복문과 조건문", f=_f,
 q="<p>어느 마을의 N일 동안의 강수량이 날짜 차례대로 주어져요. 강수량이 <b>K 이상</b>인 날을 <b>비 온 날</b>이라고 해요.</p><p>비 온 날이 가장 오래 이어진 것은 며칠인지 구하는 프로그램을 작성해 주세요. 비 온 날이 하루도 없으면 답은 0이에요.</p>",
 i=["첫째 줄에 날의 수 N과 기준 K가 공백으로 나뉘어 주어져요.", "둘째 줄에 N일의 강수량이 공백으로 나뉘어 주어져요."], o="비 온 날이 가장 오래 이어진 날의 수를 출력해요.", lim=["1 ≤ N ≤ 1000", "1 ≤ K ≤ 100", "0 ≤ 강수량 ≤ 100", "주어지는 수는 모두 정수예요."],
 sub=[(20, "N = 3", lambda: [f"3 {k}\n{J(a)}" for k, a in ((10, (10, 9, 30)), (5, (5, 5, 5)), (50, (1, 2, 3)), (20, (0, 40, 20)), (7, (9, 8, 0)))]),
      (30, "비 온 날은 모두 한 덩어리로 이어져 있어요.", lambda: [f"{a+b+c} 30\n{J(arr(a,0,29)+arr(b,30,100)+arr(c,0,29))}" for a, b, c in ((4, 6, 5), (0, 9, 3), (20, 70, 0), (300, 400, 300), (10, 1, 10))]),
      (50, "추가 조건이 없어요.", lambda: [f"{n} {k}\n{J(arr(n,0,100))}" for n, k in ((1, 100), (12, 40), (100, 20), (1000, 10), (1000, 60), (999, 1))] + [f"8 5\n0 5 5 0 5 5 5 5"])],
 ex=[("7 10\n12 3 10 25 40 0 11", "셋째 날부터 다섯째 날까지 3일 동안 강수량이 10 이상이에요."), ("4 50\n49 0 20 30", "강수량이 50 이상인 날이 없어요.")],
 hint="비 온 날이면 1을 더하고, 비가 오지 않은 날이면 0으로 되돌리는 변수를 하나 만들어요.", sol="지금까지 이어진 날의 수 `now`와 가장 길었던 값 `best`를 기억해요.|강수량이 K 이상이면 `now`를 1 늘리고 `best`보다 크면 바꿔요. K보다 작으면 `now`를 0으로 만들어요. `best`를 마지막 날에만 고치면 중간에 가장 긴 때를 놓쳐요.",
 cpp="""int n, k, now = 0, best = 0;
cin >> n >> k;
for (int i = 0; i < n; i++) {
    int x;
    cin >> x;
    if (x >= k) now++;
    else now = 0;
    if (now > best) best = now;
}
cout << best << endl;""",
 py="""n, k = map(int, input().split())
a = list(map(int, input().split()))
now = best = 0
for x in a:
    if x >= k:
        now += 1
    else:
        now = 0
    best = max(best, now)
print(best)""")
def _f(s):
    n, *a = ints(s); return min(abs(sum(a[:i]) - sum(a[i:])) for i in range(1, n))
prob((1, 2), n="책꽂이 나누기", t="구간의 합", f=_f,
 q="<p>책 N권이 한 줄로 꽂혀 있어요. 한 곳에 칸막이를 넣어 <b>왼쪽 책과 오른쪽 책</b>으로 나누려고 해요. 양쪽에 책이 적어도 한 권씩 있어야 하고, 책의 차례는 바꿀 수 없어요.</p><p>왼쪽 책 무게의 합과 오른쪽 책 무게의 합의 <b>차이</b>가 가장 작을 때, 그 차이를 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 책의 수 N이 주어져요.", "둘째 줄에 책의 무게 N개가 왼쪽부터 공백으로 나뉘어 주어져요."], o="두 합의 차이의 최솟값을 출력해요.", lim=["2 ≤ N ≤ 1000", "1 ≤ 책의 무게 ≤ 1000", "주어지는 수는 모두 정수예요."],
 sub=[(20, "N = 2", lambda: ["2\n5 9", "2\n9 5", "2\n7 7", "2\n1000 1"]), (30, "책의 무게가 모두 같아요.", lambda: [f"{n}\n{J([w]*n)}" for n, w in ((3, 4), (8, 1000), (501, 17), (1000, 3), (7, 1))]),
      (40, "N ≤ 100", lambda: [f"{n}\n{J(arr(n,1,1000))}" for n in (3, 5, 10, 60, 100)] + ["5\n1 1 1 1 1000", "4\n900 1 1 1"]), (60, "추가 조건이 없어요.", lambda: [f"{n}\n{J(sorted(arr(n,1,1000),reverse=r))}" for n, r in ((1000, 0), (1000, 1), (997, 0))] + [f"1000\n{J(arr(1000,1,1000))}" for _ in range(3)])],
 ex=[("5\n3 1 4 2 6", "왼쪽에 3, 1, 4를 두면 8과 8이라 차이가 0이에요."), ("3\n10 2 3", "10과 5로 나눌 때 차이가 5예요. 12와 3으로 나누면 9예요.")],
 hint="무게를 모두 더해 두면, 왼쪽의 합만 알아도 오른쪽의 합을 뺄셈으로 구할 수 있어요.", sol="모든 무게의 합 `total`을 먼저 구해요. 왼쪽부터 한 권씩 더한 합이 `left`이면 오른쪽의 합은 `total - left`예요.|칸막이를 넣을 수 있는 N − 1곳에서 차이를 구해 가장 작은 값을 골라요. 마지막 책 뒤에는 칸막이를 넣을 수 없으니 N번째까지 가면 안 돼요.",
 cpp="""int n, a[1000], total = 0;
cin >> n;
for (int i = 0; i < n; i++) {
    cin >> a[i];
    total += a[i];
}
int left = 0, best = 1000000000;
for (int i = 0; i < n - 1; i++) {
    left += a[i];
    int d = abs(total - left - left);
    if (d < best) best = d;
}
cout << best << endl;""",
 py="""n = int(input())
a = list(map(int, input().split()))
total = sum(a)
left = 0
best = 10 ** 9
for i in range(n - 1):
    left += a[i]
    best = min(best, abs(total - left - left))
print(best)""")
def _f(s):
    n, k, *a = ints(s); return sum(a.count(x) * (a.count(x) - 1) // 2 if x + x == k else a.count(x) * a.count(k - x) for x in set(a) if x + x <= k)
prob((1, 3), n="딱 맞는 두 봉지", t="개수 세기 배열", f=_f,
 q="<p>사탕 봉지 N개에 사탕이 들어 있어요. 봉지 두 개를 골라 사탕의 수를 더했을 때 <b>정확히 K개</b>가 되는 방법의 수를 구하는 프로그램을 작성해 주세요.</p><p>사탕의 수가 같아도 <b>서로 다른 봉지</b>예요. 두 봉지를 고르는 차례는 상관없어요.</p>",
 i=["첫째 줄에 봉지의 수 N과 만들 수 K가 공백으로 나뉘어 주어져요.", "둘째 줄에 봉지에 든 사탕의 수 N개가 공백으로 나뉘어 주어져요."], o="두 봉지를 고르는 방법의 수를 출력해요.", lim=["2 ≤ N ≤ 20000", "1 ≤ 사탕의 수 ≤ 1000", "2 ≤ K ≤ 2000", "주어지는 수는 모두 정수예요."],
 sub=[(40, "N ≤ 100", lambda: [f"{n} {k}\n{J(arr(n,1,m))}" for n, k, m in ((2, 6, 5), (10, 10, 9), (50, 20, 19), (100, 30, 30), (100, 1000, 1000))] + ["4 8\n4 4 4 4"]),
      (40, "사탕의 수가 모두 달라요.", lambda: [f"{n} {k}\n{J(R.sample(range(1,1001),n))}" for n, k in ((900, 1001), (1000, 1000), (1000, 2000), (700, 500))]),
      (70, "추가 조건이 없어요.", lambda: [f"{n} {k}\n{J(arr(n,1,m))}" for n, k, m in ((20000, 1000, 1000), (20000, 40, 40), (15000, 1501, 1000))] + [f"20000 20\n{J([10]*20000)}"])],
 ex=[("5 7\n3 4 5 2 4", "3과 첫 번째 4, 3과 두 번째 4, 5와 2를 고르면 7개예요."), ("3 6\n3 3 3", "세 봉지 가운데 두 봉지를 고르는 방법은 3가지예요.")],
 hint="봉지를 차례로 보면서, 지금까지 나온 봉지 가운데 K에서 지금 수를 뺀 것이 몇 개인지 알면 돼요.", sol="두 봉지를 모두 견주면 N이 20000일 때 2억 번쯤 견주어야 해서 시간이 오래 걸려요.|사탕의 수마다 지금까지 몇 봉지가 나왔는지 배열 `cnt`에 적어요. 사탕이 x개인 봉지를 볼 때 `cnt[K - x]`를 답에 더하고, 그다음 `cnt[x]`를 1 늘려요. 봉지를 한 번만 훑으면 끝나요.|K − x가 1보다 작거나 1000보다 크면 그런 봉지는 없어요.",
 cpp="""int n, k, cnt[1001] = {0}, ans = 0;
cin >> n >> k;
for (int i = 0; i < n; i++) {
    int x;
    cin >> x;
    if (k - x >= 1 && k - x <= 1000) ans += cnt[k - x];
    cnt[x]++;
}
cout << ans << endl;""",
 py="""n, k = map(int, input().split())
a = list(map(int, input().split()))
cnt = [0] * 1001
ans = 0
for x in a:
    if 1 <= k - x <= 1000:
        ans += cnt[k - x]
    cnt[x] += 1
print(ans)""")

# ---- 2회
def _f(s):
    n, *a = ints(s); b = [1] + a; return f"{sum(len(range(min(p), max(p))) for p in zip(b, a))} {max(b)}"
prob((2, 1), n="엘리베이터 일기", t="차이 더하기", f=_f,
 q="<p>엘리베이터가 <b>1층</b>에 있어요. 버튼을 누른 층이 차례대로 주어지면 엘리베이터는 그 차례 그대로 움직여요.</p><p>엘리베이터가 움직인 층수를 모두 더한 값과, 지금까지 있었던 가장 높은 층을 구하는 프로그램을 작성해 주세요. 3층에서 7층으로 가면 4층을 움직인 것이에요.</p>",
 i=["첫째 줄에 버튼을 누른 횟수 N이 주어져요.", "둘째 줄에 누른 층 N개가 차례대로 공백으로 나뉘어 주어져요."], o="움직인 층수의 합과 가장 높은 층을 공백으로 나누어 한 줄에 출력해요.", lim=["1 ≤ N ≤ 1000", "1 ≤ 누른 층 ≤ 100", "주어지는 수는 모두 정수예요."],
 sub=[(20, "N = 1", lambda: ["1\n1", "1\n2", "1\n100", "1\n37"]), (30, "누른 층은 바로 앞에 누른 층보다 낮지 않아요.", lambda: [f"{n}\n{J(sorted(arr(n,1,100)))}" for n in (2, 5, 40, 1000)]), (50, "추가 조건이 없어요.", lambda: [f"{n}\n{J(arr(n,1,100))}" for n in (2, 9, 50, 500, 1000, 1000)] + ["3\n1 1 1"])],
 ex=[("3\n5 2 8", "1층에서 5층까지 4, 2층까지 3, 8층까지 6이라 모두 13이에요. 가장 높은 층은 8층이에요."), ("2\n1 1", "계속 1층에 있었어요.")],
 hint="두 층의 차이는 큰 수에서 작은 수를 빼야 해요. `abs`를 쓰면 쉬워요.", sol="지금 있는 층을 `now`에 1로 두고 시작해요. 누른 층이 x이면 `abs(x - now)`를 더하고 `now`를 x로 바꿔요.|처음에 1층에 있었다는 것을 잊지 마세요.",
 cpp="""int n, now = 1, total = 0, top = 1;
cin >> n;
for (int i = 0; i < n; i++) {
    int x;
    cin >> x;
    total += abs(x - now);
    now = x;
    if (x > top) top = x;
}
cout << total << " " << top << endl;""",
 py="""n = int(input())
a = list(map(int, input().split()))
now = 1
total = 0
top = 1
for x in a:
    total += abs(x - now)
    now = x
    top = max(top, x)
print(total, top)""")
def _f(s):
    l = s.split(); n, m = int(l[0]), int(l[1]); z = 0; seen = {0}
    for c in l[3]:
        w = z + {"U": -1j, "D": 1j, "L": -1, "R": 1}[c]
        if w.real in range(m) and w.imag in range(n): z = w; seen.add(z)
    return len(seen)
_mv = lambda k, w="UDLR": "".join(R.choice(w) for _ in range(k))
prob((2, 2), n="달팽이 발자국", t="2차원 배열과 움직이기", f=_f,
 q="<p>세로 N칸, 가로 M칸인 텃밭의 <b>왼쪽 위 칸</b>에 달팽이가 있어요. 달팽이는 명령을 차례대로 따라 한 칸씩 움직여요.</p><ul><li><code>U</code>는 위, <code>D</code>는 아래, <code>L</code>은 왼쪽, <code>R</code>은 오른쪽이에요.</li><li>텃밭 밖으로 나가게 되는 명령은 <b>무시하고</b> 그 자리에 있어요.</li></ul><p>달팽이가 한 번이라도 있었던 칸은 모두 몇 칸인지 구하는 프로그램을 작성해 주세요. 처음 칸도 세요.</p>",
 i=["첫째 줄에 텃밭의 크기 N과 M이 공백으로 나뉘어 주어져요.", "둘째 줄에 명령의 수 K가 주어져요.", "셋째 줄에 명령 K개가 공백 없이 이어진 글로 주어져요."], o="달팽이가 있었던 칸의 수를 출력해요.", lim=["1 ≤ N, M ≤ 50", "1 ≤ K ≤ 1000"],
 sub=[(30, "N = 1이고 명령은 R뿐이에요.", lambda: [f"1 {m}\n{k}\n{'R'*k}" for m, k in ((5, 3), (5, 9), (1, 4), (50, 1000), (50, 49))]), (50, "텃밭 밖으로 나가게 되는 명령은 없어요.", lambda: ["4 5\n10\nRDRDLURRDD", "3 3\n8\nDDRRUULD", "50 50\n98\n" + "RD" * 49, "2 50\n200\n" + ("R" * 49 + "D" + "L" * 49 + "U") * 2]),
      (70, "추가 조건이 없어요.", lambda: [f"{n} {m}\n{k}\n{_mv(k)}" for n, m, k in ((1, 1, 20), (3, 4, 30), (10, 10, 300), (50, 50, 1000))] + [f"{n} {m}\n1000\n{_mv(1000,'DDRRUL')}" for n, m in ((50, 30), (20, 50))])],
 ex=[("3 3\n6\nRRRDLL", "세 번째 R은 텃밭 밖이라 무시해요. 있었던 칸은 윗줄 3칸과 가운뎃줄 3칸이에요."), ("2 2\n4\nRLRL", "두 칸을 왔다 갔다 했어요.")],
 hint="움직인 다음의 칸을 먼저 계산해 보고, 텃밭 안일 때만 정말로 옮겨요.", sol="칸마다 다녀갔는지 적는 2차원 배열 `v`를 만들어요.|명령마다 새 자리 (nr, nc)를 구하고 0 ≤ nr < N, 0 ≤ nc < M일 때만 옮겨요. 처음 가 보는 칸이면 답을 1 늘려요.|칸의 수를 셀 때 같은 칸을 두 번 세지 않는 것이 중요해요.",
 cpp="""int n, m, k;
string s;
cin >> n >> m >> k >> s;
int v[50][50] = {0};
int r = 0, c = 0, ans = 1;
v[0][0] = 1;
for (int i = 0; i < k; i++) {
    int nr = r, nc = c;
    if (s[i] == 'U') nr--;
    if (s[i] == 'D') nr++;
    if (s[i] == 'L') nc--;
    if (s[i] == 'R') nc++;
    if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
    r = nr;
    c = nc;
    if (v[r][c] == 0) {
        v[r][c] = 1;
        ans++;
    }
}
cout << ans << endl;""",
 py="""n, m = map(int, input().split())
k = int(input())
s = input()
v = [[0] * m for _ in range(n)]
v[0][0] = 1
r = c = 0
ans = 1
for x in s:
    nr, nc = r, c
    if x == "U":
        nr -= 1
    if x == "D":
        nr += 1
    if x == "L":
        nc -= 1
    if x == "R":
        nc += 1
    if nr < 0 or nr >= n or nc < 0 or nc >= m:
        continue
    r, c = nr, nc
    if v[r][c] == 0:
        v[r][c] = 1
        ans += 1
print(ans)""")
def _f(s):      # 끝나는 시각마다 가장 많은 수를 적는 방법
    n, *a = ints(s); ev = {}
    for x, y in zip(a[::2], a[1::2]): ev.setdefault(y, []).append(x)
    d = [0] * 1002
    for t in range(1, 1001): d[t] = max([d[t - 1]] + [d[x] + 1 for x in ev.get(t, [])])
    return d[1000]
_iv = lambda n, w, M=1000: f"{n}\n" + "\n".join(f"{a} {min(M, a + ri(1, w))}" for a in arr(n, 0, M - 1))
prob((2, 3), n="체험 교실 고르기", t="그리디와 정렬", f=_f,
 q="<p>과학관에 체험 교실이 N개 있어요. 교실마다 시작하는 시각과 끝나는 시각이 정해져 있어요. <b>한 번에 한 교실</b>에만 갈 수 있고, 들어가면 끝날 때까지 있어야 해요.</p><p>한 교실이 끝나는 시각에 <b>바로 시작하는</b> 다른 교실에는 갈 수 있어요. 갈 수 있는 교실의 수의 최댓값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 교실의 수 N이 주어져요.", "다음 N줄에 한 교실의 시작 시각 S와 끝 시각 E가 공백으로 나뉘어 주어져요."], o="갈 수 있는 교실의 수의 최댓값을 출력해요.", lim=["1 ≤ N ≤ 300", "0 ≤ S < E ≤ 1000", "주어지는 수는 모두 정수예요."],
 sub=[(30, "N ≤ 2", lambda: ["1\n0 1000", "2\n1 5\n5 9", "2\n1 6\n5 9", "2\n8 9\n1 3", "2\n0 10\n3 4"]), (50, "교실마다 걸리는 시간이 모두 같아요.", lambda: [f"{n}\n" + "\n".join(f"{a} {a+w}" for a in arr(n, 0, 1000 - w)) for n, w in ((5, 200), (40, 30), (300, 7), (300, 100))]), (70, "추가 조건이 없어요.", lambda: [_iv(4, 500), _iv(20, 300), _iv(300, 40), _iv(300, 900), _iv(300, 5), "4\n0 100\n1 3\n3 5\n90 200", "3\n0 6\n5 8\n7 20"])],
 ex=[("4\n1 4\n3 5\n4 7\n6 9", "1시부터 4시, 4시부터 7시까지 두 교실에 갈 수 있어요. 세 교실에 가는 방법은 없어요."), ("3\n0 10\n1 3\n3 6", "가장 긴 교실을 빼고 나머지 두 곳에 가요.")],
 hint="다음 교실에 갈 시간을 가장 많이 남기려면 어떤 교실부터 골라야 할까요?", sol="<b>끝나는 시각이 가장 빠른 교실</b>을 고르면 남는 시간이 가장 많아요. 이렇게 지금 가장 좋은 것을 고르는 방법을 그리디라고 해요.|마지막에 간 교실이 끝난 시각을 `now`에 두고, `now` 이후에 시작하는 교실 가운데 가장 빨리 끝나는 것을 찾아요. 더 없을 때까지 되풀이해요.|N이 300이라서 되풀이할 때마다 모두 훑어도 충분히 빨라요. 끝나는 시각으로 정렬해도 돼요.",
 cpp="""int n, s[300], e[300];
cin >> n;
for (int i = 0; i < n; i++) cin >> s[i] >> e[i];
int now = 0, ans = 0;
while (true) {
    int best = 2000;
    for (int i = 0; i < n; i++)
        if (s[i] >= now && e[i] < best) best = e[i];
    if (best == 2000) break;
    now = best;
    ans++;
}
cout << ans << endl;""",
 py="""n = int(input())
a = []
for i in range(n):
    s, e = map(int, input().split())
    a.append((e, s))
a.sort()
now = 0
ans = 0
for e, s in a:
    if s >= now:
        now = e
        ans += 1
print(ans)""")

# ---- 3회
def _f(s):
    n, *a = ints(s); a.sort(); b = [(-len(list(g)), k) for k, g in itertools.groupby(a)]; c, k = min(b); return f"{k} {-c}"
prob((3, 1), n="인기 있는 번호", t="개수 세기", f=_f,
 q="<p>친구 N명이 좋아하는 번호를 하나씩 적었어요. <b>가장 많이 나온 번호</b>와 그 번호를 적은 친구의 수를 구하는 프로그램을 작성해 주세요.</p><p>가장 많이 나온 번호가 여러 개이면 <b>가장 작은 번호</b>를 골라요.</p>",
 i=["첫째 줄에 친구의 수 N이 주어져요.", "둘째 줄에 친구들이 적은 번호 N개가 공백으로 나뉘어 주어져요."], o="번호와 그 번호를 적은 친구의 수를 공백으로 나누어 한 줄에 출력해요.", lim=["1 ≤ N ≤ 1000", "1 ≤ 번호 ≤ 100", "주어지는 수는 모두 정수예요."],
 sub=[(20, "번호는 1 또는 2예요.", lambda: [f"{n}\n{J(arr(n,1,2))}" for n in (1, 5, 30, 999)] + ["4\n2 1 2 1"]), (30, "가장 많이 나온 번호는 하나뿐이에요.", lambda: [f"{len(a)}\n{J(R.sample(a,len(a)))}" for a in ([7, 7, 7, 3, 3, 9], [100] * 12 + list(range(1, 90)), [50] * 300 + [51] * 299 + [2] * 298, [1])]), (50, "추가 조건이 없어요.", lambda: [f"{n}\n{J(arr(n,1,m))}" for n, m in ((3, 100), (10, 4), (100, 100), (1000, 100), (1000, 9))] + ["3\n100 99 98"])],
 ex=[("6\n4 7 4 9 7 1", "4와 7이 두 번씩 나왔어요. 더 작은 번호는 4예요."), ("1\n100", "번호가 하나뿐이에요.")],
 hint="번호마다 칸을 하나씩 만들어 몇 번 나왔는지 세요.", sol="배열 `cnt`에 번호마다 나온 횟수를 적어요.|1번부터 100번까지 차례로 보며 지금까지의 가장 큰 값보다 <b>클 때만</b> 바꿔요. 같을 때는 바꾸지 않으니 저절로 작은 번호가 남아요.",
 cpp="""int n, cnt[101] = {0};
cin >> n;
for (int i = 0; i < n; i++) {
    int x;
    cin >> x;
    cnt[x]++;
}
int best = 1;
for (int i = 2; i <= 100; i++)
    if (cnt[i] > cnt[best]) best = i;
cout << best << " " << cnt[best] << endl;""",
 py="""n = int(input())
a = list(map(int, input().split()))
cnt = [0] * 101
for x in a:
    cnt[x] += 1
best = 1
for i in range(2, 101):
    if cnt[i] > cnt[best]:
        best = i
print(best, cnt[best])""")
def _f(s):      # 나중에 나간 작은 수 가운데 커지는 짝이 있으면 만들 수 없다
    n, *a = ints(s); suf = []
    for x in reversed(a):      # x보다 작은 뒤쪽 수들은 줄어드는 차례여야 한다
        low = [y for y in suf if y < x]
        if low != sorted(low): return "NO"
        suf.append(x)
    return "YES"
def _st(n):
    a, st, o, k = [], [], [], 1
    while len(o) < n:
        if k <= n and (not st or R.random() < .55): st.append(k); k += 1
        else: o.append(st.pop())
    return o
def _swap(a):
    a = a[:]; i = ri(0, len(a) - 2); a[i], a[i + 1] = a[i + 1], a[i]; return a
_ln = lambda a: f"{len(a)}\n{J(a)}"
prob((3, 2), n="주차장 골목", t="스택", f=_f,
 q="<p>막다른 골목이 주차장이에요. 자동차가 <b>1번부터 N번까지 번호 차례대로</b> 골목에 들어와요. 골목은 좁아서 <b>가장 나중에 들어온 차</b>만 나갈 수 있어요. 차는 언제든 나갈 수 있어서, 모두 들어오기 전에 나가도 돼요. 한 번 나간 차는 다시 들어오지 않아요.</p><p>자동차가 나간 차례가 주어질 때, 그런 차례로 나갈 수 있는지 알아내는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 자동차의 수 N이 주어져요.", "둘째 줄에 나간 차례대로 자동차의 번호 N개가 공백으로 나뉘어 주어져요. 1부터 N까지의 수가 한 번씩 나와요."], o="그런 차례로 나갈 수 있으면 YES, 나갈 수 없으면 NO를 출력해요.", lim=["1 ≤ N ≤ 300"],
 sub=[(40, "N = 3", lambda: [_ln(list(p)) for p in itertools.permutations((1, 2, 3))]), (50, "맨 먼저 나간 차는 N번이에요.", lambda: [_ln(a) for a in ([5, 4, 3, 2, 1], [5, 4, 2, 3, 1], [1], list(range(300, 0, -1)), [300] + _swap(list(range(299, 0, -1))), [8, 1, 2, 3, 4, 5, 6, 7])]), (60, "추가 조건이 없어요.", lambda: [_ln(_st(n)) for n in (6, 40, 300, 300)] + [_ln(R.sample(range(1, n + 1), n)) for n in (5, 50, 300)] + [_ln([2, 1, 4, 5, 3, 7, 6][::1]), _ln([2, 3, 5, 1, 4])])],
 ex=[("4\n2 1 4 3", "1, 2가 들어오고 2, 1이 나가요. 그다음 3, 4가 들어오고 4, 3이 나가요."), ("3\n3 1 2", "3이 나갈 때 골목에는 1과 2가 있고, 2가 더 나중에 들어왔어요. 1이 먼저 나갈 수 없어요.")],
 hint="골목을 스택으로 생각하고 정말로 넣고 빼 보세요. 나갈 차가 맨 위에 올 때까지 차를 넣어요.", sol="나갈 차례의 번호 x마다 이렇게 해요. x번이 아직 들어오지 않았으면 x번까지 차례로 스택에 넣어요.|이제 스택의 맨 위가 x이면 꺼내고, x가 아니면 그 차는 다른 차에 막혀 있으니 답은 NO예요. 끝까지 막히지 않으면 YES예요.",
 cpp="""int n, st[300], top = 0, next = 1;
bool ok = true;
cin >> n;
for (int i = 0; i < n; i++) {
    int x;
    cin >> x;
    while (next <= x) {
        st[top] = next;
        top++;
        next++;
    }
    if (top > 0 && st[top - 1] == x) top--;
    else ok = false;
}
if (ok) cout << "YES" << endl;
else cout << "NO" << endl;""",
 py="""n = int(input())
a = list(map(int, input().split()))
st = []
nxt = 1
ok = True
for x in a:
    while nxt <= x:
        st.append(nxt)
        nxt += 1
    if st and st[-1] == x:
        st.pop()
    else:
        ok = False
        break
print("YES" if ok else "NO")""")
def _f(s):      # 뒤에서부터 구한다
    n, *a = ints(s); d = {n: a[-1]}
    for i in range(n - 1, 0, -1): d[i] = a[i - 1] + max(d[j] for j in (i + 1, i + 2) if j in d)
    return max(d[j] for j in (1, 2) if j in d)
prob((3, 3), n="연잎 건너기", t="동적 계획법", f=_f,
 q="<p>연못에 연잎 N장이 한 줄로 떠 있어요. 연잎마다 점수가 적혀 있고, <b>0보다 작은 점수</b>도 있어요. 개구리는 땅에서 출발해 <b>한 번에 한 장이나 두 장 앞</b>의 연잎으로 뛰어요. 땅에서는 첫 번째나 두 번째 연잎으로 뛸 수 있어요.</p><p>개구리는 반드시 <b>마지막 연잎</b>을 밟아야 해요. 밟은 연잎의 점수를 모두 더한 값의 최댓값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 연잎의 수 N이 주어져요.", "둘째 줄에 연잎의 점수 N개가 앞에서부터 공백으로 나뉘어 주어져요."], o="점수의 합의 최댓값을 출력해요.", lim=["1 ≤ N ≤ 1000", "−1000 ≤ 점수 ≤ 1000", "주어지는 수는 모두 정수예요."],
 sub=[(30, "점수가 모두 0보다 커요.", lambda: [f"{n}\n{J(arr(n,1,1000))}" for n in (1, 2, 10, 1000)]), (50, "N ≤ 15", lambda: ["1\n-5", "2\n-3 -4", "2\n7 -4", "3\n-1 -1 -1"] + [f"{n}\n{J(arr(n,-20,20))}" for n in (4, 8, 15, 15)]), (70, "추가 조건이 없어요.", lambda: [f"{n}\n{J(arr(n,-1000,h))}" for n, h in ((100, 1000), (1000, 1000), (1000, -1), (999, 300), (1000, 0))])],
 ex=[("5\n3 -2 -4 5 1", "3, −2, 5, 1을 밟으면 7점이에요. −4는 뛰어넘어요."), ("3\n-1 -5 -2", "첫 번째와 세 번째를 밟으면 −3점이에요. 마지막 연잎은 꼭 밟아야 해요.")],
 hint="i번째 연잎까지 왔을 때의 가장 큰 합은, 바로 앞이나 그 앞의 연잎까지의 가장 큰 합으로 구할 수 있어요.", sol="`d[i]`를 i번째 연잎을 밟았을 때의 가장 큰 합이라고 해요. i번째에는 i − 1번째나 i − 2번째에서 올 수 있으니 `d[i] = max(d[i-1], d[i-2]) + a[i]`예요.|땅을 0번으로 보고 `d[0] = 0`으로 둬요. 첫 번째 연잎은 땅에서만 올 수 있어요. 답은 `d[N]`이에요.|답이 0보다 작을 수도 있으니 0과 견주면 안 돼요.",
 cpp="""int n, a[1001], d[1001];
cin >> n;
for (int i = 1; i <= n; i++) cin >> a[i];
d[0] = 0;
d[1] = a[1];
for (int i = 2; i <= n; i++) d[i] = max(d[i - 1], d[i - 2]) + a[i];
cout << d[n] << endl;""",
 py="""n = int(input())
a = [0] + list(map(int, input().split()))
d = [0] * (n + 1)
d[1] = a[1]
for i in range(2, n + 1):
    d[i] = max(d[i - 1], d[i - 2]) + a[i]
print(d[n])""")

# ---- 4회
def _f(s):
    l = s.split()[1:]; return sum(min(l.count(f"{i}L"), l.count(f"{i}R")) for i in range(200, 301))
_sh = lambda n, a, b: f"{n}\n" + " ".join(f"{ri(a,b)}{R.choice('LR')}" for _ in range(n))
prob((4, 1), n="신발 짝 찾기", t="개수 세기와 문자열", f=_f,
 q="<p>신발장에 신발이 한 짝씩 N짝 있어요. 신발마다 크기와 어느 발인지가 <code>230L</code>처럼 적혀 있어요. <code>L</code>은 왼발, <code>R</code>은 오른발이에요.</p><p><b>크기가 같은 왼발과 오른발</b>을 짝지어 한 켤레를 만들어요. 만들 수 있는 켤레의 수의 최댓값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 신발의 수 N이 주어져요.", "둘째 줄에 신발 N짝이 공백으로 나뉘어 주어져요. 앞의 세 글자는 크기, 마지막 글자는 L 또는 R이에요."], o="만들 수 있는 켤레의 수를 출력해요.", lim=["1 ≤ N ≤ 1000", "200 ≤ 신발의 크기 ≤ 300", "신발의 크기는 정수예요."],
 sub=[(20, "N = 2", lambda: ["2\n230L 230R", "2\n230R 230L", "2\n230L 230L", "2\n240L 230R"]), (30, "신발의 크기가 모두 같아요.", lambda: [_sh(n, k, k) for n, k in ((1, 200), (7, 300), (100, 255), (1000, 210))]), (50, "추가 조건이 없어요.", lambda: [_sh(n, a, b) for n, a, b in ((5, 230, 231), (30, 220, 226), (200, 200, 300), (1000, 200, 300), (999, 250, 255))])],
 ex=[("6\n230L 240R 230R 230L 240R 250L", "230이 한 켤레예요. 240은 오른발만, 250은 왼발만 있어요."), ("4\n200L 200R 200R 200L", "두 켤레를 만들 수 있어요.")],
 hint="크기마다 왼발의 수와 오른발의 수를 따로 세요. 켤레의 수는 둘 가운데 더 작은 수예요.", sol="신발을 글자로 입력받아 앞의 세 글자를 수로 바꾸고, 마지막 글자로 왼발과 오른발을 나누어 세요.|크기마다 두 수 가운데 작은 수를 더하면 답이에요.",
 cpp="""int n, l[301] = {0}, r[301] = {0};
cin >> n;
for (int i = 0; i < n; i++) {
    string s;
    cin >> s;
    int x = (s[0] - '0') * 100 + (s[1] - '0') * 10 + (s[2] - '0');
    if (s[3] == 'L') l[x]++;
    else r[x]++;
}
int ans = 0;
for (int x = 200; x <= 300; x++) ans += min(l[x], r[x]);
cout << ans << endl;""",
 py="""n = int(input())
a = input().split()
l = [0] * 301
r = [0] * 301
for s in a:
    x = int(s[:3])
    if s[3] == "L":
        l[x] += 1
    else:
        r[x] += 1
ans = 0
for x in range(200, 301):
    ans += min(l[x], r[x])
print(ans)""")
def _f(s):
    n, k, *a = ints(s); return max(sum(a[(i + j) % n] for j in range(k)) for i in range(n))
prob((4, 2), n="빙글빙글 간식 접시", t="슬라이딩 윈도와 원형 배열", f=_f,
 q="<p>둥근 식탁에 간식 접시 N개가 <b>원 모양</b>으로 놓여 있어요. 마지막 접시의 다음은 첫 번째 접시예요. 접시마다 맛 점수가 있어요.</p><p><b>이어진 접시 K개</b>를 골라 맛 점수를 더할 때, 그 합의 최댓값을 구하는 프로그램을 작성해 주세요.</p>",
 i=["첫째 줄에 접시의 수 N과 고를 접시의 수 K가 공백으로 나뉘어 주어져요.", "둘째 줄에 맛 점수 N개가 놓인 차례대로 공백으로 나뉘어 주어져요."], o="맛 점수의 합의 최댓값을 출력해요.", lim=["1 ≤ K ≤ N ≤ 3000", "1 ≤ 맛 점수 ≤ 1000", "주어지는 수는 모두 정수예요."],
 sub=[(30, "K = 1", lambda: [f"{n} 1\n{J(arr(n,1,1000))}" for n in (1, 5, 100, 3000)]), (50, "N ≤ 100", lambda: [f"{n} {k}\n{J(arr(n,1,1000))}" for n, k in ((2, 2), (5, 2), (10, 9), (100, 40), (100, 100))] + ["5 3\n9 1 1 1 9", "6 2\n8 1 1 1 1 9"]), (70, "추가 조건이 없어요.", lambda: [f"{n} {k}\n{J(arr(n,1,1000))}" for n, k in ((3000, 1500), (3000, 2999), (3000, 3000), (2900, 1200))] + [f"3000 1500\n{J(arr(800,500,1000)+arr(1400,1,100)+arr(800,500,1000))}"])],
 ex=[("5 3\n4 1 2 6 5", "네 번째, 다섯 번째, 첫 번째 접시를 고르면 6 + 5 + 4 = 15예요."), ("3 3\n1 2 3", "세 접시를 모두 골라요.")],
 hint="고른 곳을 한 칸 옮기면 하나가 빠지고 하나가 들어와요. 처음부터 다시 더할 필요가 없어요.", sol="처음 K개의 합을 구해요. 시작하는 곳을 한 칸 옮길 때마다 맨 앞의 점수를 빼고 새로 들어온 점수를 더해요.|원 모양이라서 새로 들어오는 칸의 번호는 `(i + k) % n`이에요. 나머지를 쓰면 마지막 다음에 첫 번째로 돌아가요.|이어진 K개를 시작하는 곳마다 새로 더하면 N이 클 때 시간이 오래 걸려요.",
 cpp="""int n, k, a[3000], sum = 0;
cin >> n >> k;
for (int i = 0; i < n; i++) cin >> a[i];
for (int i = 0; i < k; i++) sum += a[i];
int best = sum;
for (int i = 0; i < n; i++) {
    sum = sum - a[i] + a[(i + k) % n];
    if (sum > best) best = sum;
}
cout << best << endl;""",
 py="""n, k = map(int, input().split())
a = list(map(int, input().split()))
total = sum(a[:k])
best = total
for i in range(n):
    total = total - a[i] + a[(i + k) % n]
    best = max(best, total)
print(best)""")
def _f(s):      # 이웃한 칸끼리 같은 묶음으로 합친다
    n, m, *g = s.split(); n, m = int(n), int(m); p = {(r, c): (r, c) for r in range(n) for c in range(m) if g[r][c] == "#"}
    def go(x):
        while p[x] != x: x = p[x]
        return x
    for r, c in list(p):
        for y in ((r + 1, c), (r, c + 1)):
            if y in p: p[go(y)] = go((r, c))
    k = {}
    for x in p: k[go(x)] = k.get(go(x), 0) + 1
    return f"{len(k)} {max(k.values(), default=0)}"
_mp = lambda n, m, q: f"{n} {m}\n" + "\n".join("".join("#" if R.random() < q else "." for _ in range(m)) for _ in range(n))
prob((4, 3), n="섬 지도", t="격자 탐색", f=_f,
 q="<p>세로 N칸, 가로 M칸인 바다 지도가 있어요. <code>#</code>은 땅, <code>.</code>은 바다예요. <b>위, 아래, 왼쪽, 오른쪽</b>으로 붙어 있는 땅은 한 섬이에요. 대각선으로만 닿은 땅은 서로 다른 섬이에요.</p><p>섬의 수와 가장 큰 섬의 칸 수를 구하는 프로그램을 작성해 주세요. 땅이 없으면 둘 다 0이에요.</p>",
 i=["첫째 줄에 지도의 크기 N과 M이 공백으로 나뉘어 주어져요.", "다음 N줄에 지도가 한 줄씩 주어져요. 한 줄은 # 또는 . M개로 이루어져요."], o="섬의 수와 가장 큰 섬의 칸 수를 공백으로 나누어 한 줄에 출력해요.", lim=["1 ≤ N, M ≤ 30"],
 sub=[(40, "N = 1", lambda: ["1 1\n#", "1 1\n.", "1 9\n##.###..#", "1 30\n" + "#" * 30] + [_mp(1, 30, .6)]), (40, "섬은 많아야 하나예요.", lambda: ["2 3\n...\n...", "3 3\n###\n#.#\n###", "4 5\n..#..\n.###.\n..#..\n..#..", "30 30\n" + "\n".join(["#" * 30] * 30)]), (70, "추가 조건이 없어요.", lambda: [_mp(n, m, q) for n, m, q in ((3, 3, .5), (8, 9, .55), (30, 30, .4), (30, 30, .6), (30, 30, .7), (25, 30, .5))] + ["2 2\n#.\n.#"])],
 ex=[("3 5\n##..#\n#..##\n..#..", "왼쪽 위의 섬은 3칸, 오른쪽 위의 섬은 3칸, 아래의 섬은 1칸이에요."), ("2 2\n..\n..", "땅이 없어요.")],
 hint="땅을 하나 찾으면, 거기에서 이어진 땅을 모두 찾아 지우면서 세요.", sol="지도를 차례로 훑다가 땅을 만나면 새 섬이에요. 그 칸을 목록에 넣고 바다로 바꿔요.|목록에서 칸을 하나씩 꺼내 네 이웃을 보고, 땅이면 바다로 바꾸고 목록에 넣어요. 목록에 들어간 칸의 수가 섬의 크기예요.|목록에 <b>넣을 때 바로</b> 바다로 바꿔야 같은 칸을 두 번 세지 않아요.",
 cpp="""int n, m;
string g[30];
cin >> n >> m;
for (int i = 0; i < n; i++) cin >> g[i];
int qr[900], qc[900], cnt = 0, best = 0;
int dr[4] = {-1, 1, 0, 0}, dc[4] = {0, 0, -1, 1};
for (int i = 0; i < n; i++)
    for (int j = 0; j < m; j++) {
        if (g[i][j] != '#') continue;
        int size = 0, now = 0;
        qr[size] = i;
        qc[size] = j;
        size++;
        g[i][j] = '.';
        while (now < size) {
            int r = qr[now], c = qc[now];
            now++;
            for (int d = 0; d < 4; d++) {
                int nr = r + dr[d], nc = c + dc[d];
                if (nr < 0 || nr >= n || nc < 0 || nc >= m) continue;
                if (g[nr][nc] != '#') continue;
                g[nr][nc] = '.';
                qr[size] = nr;
                qc[size] = nc;
                size++;
            }
        }
        cnt++;
        if (size > best) best = size;
    }
cout << cnt << " " << best << endl;""",
 py="""n, m = map(int, input().split())
g = [list(input()) for _ in range(n)]
cnt = best = 0
for i in range(n):
    for j in range(m):
        if g[i][j] != "#":
            continue
        q = [(i, j)]
        g[i][j] = "."
        for r, c in q:
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < n and 0 <= nc < m and g[nr][nc] == "#":
                    g[nr][nc] = "."
                    q.append((nr, nc))
        cnt += 1
        best = max(best, len(q))
print(cnt, best)""")

# ---- 5회
def _f(s):
    h, m, n, *a = ints(s)
    for _ in range(sum(a)):
        m += 1
        if m == 60: m = 0; h = (h + 1) % 24
    return f"{h} {m}"
prob((5, 1), n="숙제 끝나는 시각", t="몫과 나머지", f=_f,
 q="<p>지우가 H시 M분에 숙제를 시작해요. 숙제는 N가지이고, 쉬지 않고 이어서 해요. 숙제마다 걸리는 시간(분)이 주어질 때, 숙제를 <b>모두 끝내는 시각</b>을 구하는 프로그램을 작성해 주세요.</p><p>시각은 0시 0분부터 23시 59분까지로 나타내요. 23시 59분의 1분 뒤는 <b>0시 0분</b>이에요.</p>",
 i=["첫째 줄에 시작하는 시각 H와 M이 공백으로 나뉘어 주어져요.", "둘째 줄에 숙제의 수 N이 주어져요.", "셋째 줄에 숙제마다 걸리는 시간 N개가 공백으로 나뉘어 주어져요."], o="끝나는 시와 분을 공백으로 나누어 한 줄에 출력해요.", lim=["0 ≤ H ≤ 23", "0 ≤ M ≤ 59", "1 ≤ N ≤ 100", "1 ≤ 걸리는 시간 ≤ 100", "주어지는 수는 모두 정수예요."],
 sub=[(20, "숙제는 시작한 시와 같은 시에 끝나요.", lambda: ["9 0\n1\n59", "0 0\n3\n10 20 5", "23 10\n2\n20 29", "14 58\n1\n1"]), (30, "숙제는 자정이 되기 전에 끝나요.", lambda: ["9 30\n2\n40 50", "0 0\n1\n60", "13 59\n1\n1", "8 15\n5\n100 90 80 70 60", "22 59\n2\n30 30"]), (50, "추가 조건이 없어요.", lambda: ["23 59\n1\n1", "20 0\n3\n80 80 80", "0 0\n100\n" + J([100] * 100), "0 0\n16\n" + J([90] * 16)] + [f"{ri(0,23)} {ri(0,59)}\n{n}\n{J(arr(n,1,100))}" for n in (7, 40, 100)])],
 ex=[("16 40\n2\n30 25", "모두 55분이 걸려요. 16시 40분의 55분 뒤는 17시 35분이에요."), ("23 50\n1\n20", "자정이 지나 0시 10분이에요.")],
 hint="시각을 모두 분으로 바꾸어 더한 다음, 다시 시와 분으로 나누어요.", sol="H시 M분은 0시 0분부터 `H * 60 + M`분이 지난 때예요. 여기에 숙제 시간을 모두 더해요.|하루는 1440분이니 1440으로 나눈 나머지를 구해요. 60으로 나눈 몫이 시, 나머지가 분이에요.|이틀이나 사흘이 지날 수도 있어서 24를 한 번만 빼면 틀려요.",
 cpp="""int h, m, n;
cin >> h >> m >> n;
int t = h * 60 + m;
for (int i = 0; i < n; i++) {
    int x;
    cin >> x;
    t += x;
}
t %= 1440;
cout << t / 60 << " " << t % 60 << endl;""",
 py="""h, m = map(int, input().split())
n = int(input())
a = list(map(int, input().split()))
t = (h * 60 + m + sum(a)) % 1440
print(t // 60, t % 60)""")
def _f(s):      # 거꾸로 놓인 짝의 수
    n, *a = ints(s); return sum(x > y for x, y in itertools.combinations(a, 2))
prob((5, 2), n="키 순서로 서기", t="정렬 횟수", f=_f,
 q="<p>친구 N명이 한 줄로 서 있어요. 선생님은 <b>바로 옆에 붙은 두 친구</b>의 자리를 서로 바꾸게 할 수 있어요.</p><p>맨 앞부터 <b>키가 작은 차례</b>로 서게 하려면 자리를 적어도 몇 번 바꾸어야 하는지 구하는 프로그램을 작성해 주세요. 키가 같은 친구끼리는 누가 앞이어도 괜찮아요.</p>",
 i=["첫째 줄에 친구의 수 N이 주어져요.", "둘째 줄에 맨 앞부터 친구들의 키 N개가 공백으로 나뉘어 주어져요."], o="자리를 바꾸는 횟수의 최솟값을 출력해요.", lim=["1 ≤ N ≤ 200", "100 ≤ 키 ≤ 200", "주어지는 수는 모두 정수예요."],
 sub=[(30, "N ≤ 3", lambda: ["1\n150", "2\n120 110", "2\n110 110", "3\n130 120 110", "3\n120 130 110", "3\n110 130 120"]), (50, "키가 가장 작은 친구만 자리가 틀렸어요. 이 친구를 빼면 이미 키가 작은 차례로 서 있어요.", lambda: ["5\n120 130 140 150 110", "4\n120 110 130 140", f"100\n{J(sorted(arr(99,101,200))+[100])}", f"200\n{J(sorted(arr(120,101,150))+[100]+sorted(arr(79,151,200)))}"]), (70, "추가 조건이 없어요.", lambda: [f"{n}\n{J(arr(n,a,b))}" for n, a, b in ((6, 100, 110), (50, 100, 200), (200, 100, 200), (200, 100, 103))] + [f"200\n{J(sorted(arr(200,100,200),reverse=True))}", f"200\n{J([150]*200)}"])],
 ex=[("4\n130 120 140 110", "130과 120, 140과 110을 바꾸면 120 130 110 140이에요. 110을 앞으로 두 번 더 옮겨서 모두 4번이에요."), ("3\n150 150 150", "이미 알맞게 서 있어요.")],
 hint="앞에 선 친구가 더 큰 짝은 언젠가 한 번은 서로 자리를 바꾸어야 해요. 그런 짝이 몇 쌍인지 세어 보세요.", sol="옆에 붙은 두 친구를 한 번 바꾸면, 거꾸로 선 짝이 많아야 한 쌍 줄어요. 그래서 거꾸로 선 짝의 수만큼은 꼭 바꾸어야 해요.|앞이 더 큰 이웃만 바꾸면 정확히 그만큼 바꾸고 끝나요. 이중 반복문으로 앞의 키가 뒤의 키보다 큰 짝을 세면 돼요.|버블 정렬을 하면서 바꾼 횟수를 세어도 답이 같아요. 키가 같을 때 바꾸면 안 돼요.",
 cpp="""int n, a[200], ans = 0;
cin >> n;
for (int i = 0; i < n; i++) cin >> a[i];
for (int i = 0; i < n; i++)
    for (int j = i + 1; j < n; j++)
        if (a[i] > a[j]) ans++;
cout << ans << endl;""",
 py="""n = int(input())
a = list(map(int, input().split()))
ans = 0
for i in range(n):
    for j in range(i + 1, n):
        if a[i] > a[j]:
            ans += 1
print(ans)""")
def _f(s):      # 우표를 한 장씩 늘려 가며 만들 수 있는 값을 모두 적는다
    n, k, *a = ints(s); seen, F, c = {0}, {0}, 0
    while F:
        if k in F: return c
        c += 1; F = {x + y for x in F for y in a if x + y <= k} - seen; seen |= F
    return -1
prob((5, 3), n="우표 붙이기", t="동적 계획법", f=_f,
 q="<p>우체국에서 우표를 N가지 팔아요. 우표마다 값이 다르고, 같은 우표를 <b>몇 장이든</b> 쓸 수 있어요.</p><p>우표 값의 합이 <b>정확히 K원</b>이 되게 붙이려고 해요. 필요한 우표 수의 최솟값을 구하는 프로그램을 작성해 주세요. 정확히 K원을 만들 수 없으면 −1이에요.</p>",
 i=["첫째 줄에 우표의 가짓수 N과 만들 값 K가 공백으로 나뉘어 주어져요.", "둘째 줄에 우표의 값 N개가 공백으로 나뉘어 주어져요. 값은 모두 달라요."], o="필요한 우표 수의 최솟값을 출력해요. 만들 수 없으면 -1을 출력해요.", lim=["1 ≤ N ≤ 10", "1 ≤ K ≤ 1000", "1 ≤ 우표의 값 ≤ 1000", "주어지는 수는 모두 정수예요."],
 sub=[(30, "N = 1", lambda: ["1 12\n3", "1 13\n3", "1 1000\n1", "1 5\n7", "1 9\n9"]), (40, "N = 2", lambda: ["2 15\n4 7", "2 5\n4 7", "2 1000\n3 5", "2 999\n50 7", "2 11\n5 6", "2 17\n10 4"]), (80, "추가 조건이 없어요.", lambda: ["3 6\n1 3 4", "4 30\n25 10 1 15", "3 1000\n6 10 15", "3 29\n6 10 15"] + [f"{n} {k}\n{J(R.sample(range(a,b),n))}" for n, k, a, b in ((10, 1000, 7, 90), (10, 997, 30, 200), (5, 1000, 100, 400), (10, 987, 2, 40))])],
 ex=[("3 8\n1 4 5", "4원짜리 두 장이면 8원이에요. 가장 비싼 5원부터 쓰면 네 장이 필요해요."), ("2 7\n4 6", "4와 6으로는 7원을 만들 수 없어요.")],
 hint="1원부터 K원까지, 값마다 필요한 우표 수를 차례로 적어 가요.", sol="비싼 우표부터 쓰는 방법은 첫 번째 예제에서 틀려요.|`d[x]`를 x원을 만드는 가장 적은 우표 수라고 해요. 마지막에 붙인 우표가 c원이면 `d[x] = d[x - c] + 1`이에요. 모든 우표를 마지막에 붙여 보고 가장 작은 값을 골라요.|만들 수 없는 값에는 아주 큰 수를 적어 두고, 마지막에 `d[K]`가 그 수이면 −1을 출력해요.",
 cpp="""int n, k, c[10], d[1001];
cin >> n >> k;
for (int i = 0; i < n; i++) cin >> c[i];
d[0] = 0;
for (int x = 1; x <= k; x++) {
    d[x] = 100000;
    for (int i = 0; i < n; i++)
        if (x >= c[i] && d[x - c[i]] + 1 < d[x]) d[x] = d[x - c[i]] + 1;
}
if (d[k] >= 100000) cout << -1 << endl;
else cout << d[k] << endl;""",
 py="""n, k = map(int, input().split())
c = list(map(int, input().split()))
d = [0] + [100000] * k
for x in range(1, k + 1):
    for v in c:
        if x >= v:
            d[x] = min(d[x], d[x - v] + 1)
print(d[k] if d[k] < 100000 else -1)""")

HEAD = "#include <iostream>\n#include <string>\n#include <algorithm>\n#include <cstdlib>\nusing namespace std;\n\n"
wrap = lambda s: HEAD + "int main() {\n" + "".join("    " + l + "\n" for l in s.split("\n")) + "    return 0;\n}\n"
def exam(i):
    out = []
    for j in (1, 2, 3):
        p = P[i, j]; R.seed(i * 100 + j); pts = sum(s[0] for s in p["sub"]); assert pts == (100 if j == 1 else 150), (i, j, pts)
        tick = lambda s: re.sub("`(.*?)`", lambda m: "<code>" + m[1].replace("<", "&lt;") + "</code>", s)
        subs = [{"p": a, "c": c, "d": [[x, str(p["f"](x))] for x in g()]} for a, c, g in p["sub"]]
        out.append({"n": p["n"], "p": pts, "t": p["t"], "q": p["q"], "i": p["i"], "o": p["o"], "lim": p["lim"], "ex": [[a, str(p["f"](a)), w] for a, w in p["ex"]], "sub": subs, "h": tick(p["hint"]), "w": tick(p["sol"]), "cpp": wrap(p["cpp"]), "py": p["py"] + "\n"})
    return out
