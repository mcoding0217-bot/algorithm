import sys
sys.setrecursionlimit(10000)            # 재귀를 깊이 들어갈 수 있게
num = map(int, sys.stdin.read().split())

S = 0                   # 켜짐 쪽
E = 1                   # 꺼짐 쪽
g = [[], []]            # g[u] = u에서 나가는 길의 번호들
to = []                 # 길이 가는 곳
cap = []                # 길에 더 흘릴 수 있는 양
gain = [0, 0]           # 스위치를 켤 때의 이익

# u와 v의 상태가 다르면 w만큼 손해 (한 방향이면 back = 0)
def link(u, v, w, back):
    if u == v:
        return
    g[u].append(len(to))
    to.append(v)
    cap.append(w)
    g[v].append(len(to))
    to.append(u)
    cap.append(back)

n = next(num)
t = next(num)
day = [[] for d in range(t + 2)]
for i in range(1, n + 1):
    a = next(num)
    b = next(num)
    c = next(num)
    d = next(num)
    day[d].append((a, b, c, i))

part = []                       # 날마다 (시작, 끝, 스위치) 구간들
before = [0] * (n + 1)          # 지원자 앞의 스위치
after = [0] * (n + 1)           # 지원자 뒤의 스위치
for w in day:
    w.sort()
    line = []
    start = -1
    node = E                    # 맨 앞 구간은 꺼짐
    for a, b, c, i in w:
        line.append((start, a, node))
        before[i] = node
        if i == w[-1][3]:
            node = E            # 맨 뒤도 꺼짐
        else:
            node = len(g)       # 새 스위치 만들기
            g.append([])
            gain.append(0)
        after[i] = node
        start = a
        gain[before[i]] += b    # 켜짐 -> 꺼짐: +B
        gain[after[i]] -= b     # 꺼짐 -> 켜짐: -B
        link(before[i], after[i], c, c)
    line.append((start, 1001, node))
    part.append(line)

# 이웃한 두 날의 스위치가 다르면 겹친 길이만큼 야간 수당
for d in range(t + 1):
    i = j = 0
    while i < len(part[d]) and j < len(part[d + 1]):
        a1, b1, p = part[d][i]
        a2, b2, q = part[d + 1][j]
        size = min(b1, b2) - max(a1, a2)
        if size > 0:
            link(p, q, size, size)
        if b1 < b2:
            i += 1
        else:
            j += 1

answer = 0
for v in range(2, len(g)):
    if gain[v] > 0:
        answer += gain[v]
        link(S, v, gain[v], 0)
    if gain[v] < 0:
        link(v, E, -gain[v], 0)

# S에서 몇 걸음 만에 갈 수 있는지 적기
def bfs():
    level = [-1] * len(g)
    level[S] = 0
    line = [S]
    for u in line:
        for id in g[u]:
            if cap[id] > 0 and level[to[id]] < 0:
                level[to[id]] = level[u] + 1
                line.append(to[id])
    return level

# u에서 E까지 flow만큼 흘려 보내고, 흘린 양을 돌려주기
def dfs(u, flow):
    if u == E:
        return flow
    used = 0
    while turn[u] < len(g[u]):
        id = g[u][turn[u]]
        v = to[id]
        if cap[id] > 0 and level[v] == level[u] + 1:
            got = dfs(v, min(flow - used, cap[id]))
            cap[id] -= got
            cap[id ^ 1] += got
            used += got
            if used == flow:
                return used
        turn[u] += 1
    return used

# 최대 유량 = 최소 손해
level = bfs()
while level[E] >= 0:
    turn = [0] * len(g)
    answer -= dfs(S, 10 ** 9)
    level = bfs()

# 마지막 bfs에서 닿은 스위치가 켜진 스위치예요
hire = []
for i in range(1, n + 1):
    if (level[before[i]] >= 0) != (level[after[i]] >= 0):
        hire.append(i)

print(answer)
print(len(hire))
print(*hire)
#! link(u, v, w, back) :: 두 스위치를 길로 이어요. 상태가 다르면 w만큼 손해예요.
#! bfs(), dfs(…) :: 물길을 찾고 물을 흘려 보내요.
#! before, after :: 지원자 바로 앞과 뒤의 스위치예요.
