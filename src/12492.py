import sys
num = map(int, sys.stdin.buffer.read().split())

n = next(num)
a = [0] + [next(num) for i in range(n)]
up = [0] + [next(num) for i in range(n - 1)] + [n]      # 위쪽 쉼터
length = [0] + [next(num) for i in range(n - 1)] + [0]

# up[j]는 언제나 j보다 커서, 작은 번호부터 보면 아래쪽이 먼저예요
size = [1] * (n + 1)            # 내 아래에 달린 쉼터 수 (나도 세요)
size[0] = 0
heavy = [0] * (n + 1)           # 아래쪽 쉼터 중 가장 크게 자란 쪽
for j in range(1, n):
    p = up[j]
    size[p] += size[j]
    if size[j] > size[heavy[p]]:
        heavy[p] = j

# 큰 번호부터 보며 꼭대기에서의 거리와 큰길의 시작을 구해요
far = [0] * (n + 1)             # 꼭대기(n번)에서의 거리
top = [n] * (n + 1)             # 내가 있는 큰길의 맨 위 쉼터
for j in range(n - 1, 0, -1):
    p = up[j]
    far[j] = far[p] + length[j]
    top[j] = top[p] if heavy[p] == j else j

# 두 쉼터 사이의 거리
def dist(u, v):
    total = far[u] + far[v]
    while top[u] != top[v]:     # 같은 큰길에 올 때까지 위로 올라가요
        if top[u] < top[v]:
            u = up[top[u]]
        else:
            v = up[top[v]]
    return total - 2 * far[max(u, v)]       # 큰 번호가 만나는 곳이에요

team = list(range(n + 1))       # 묶음의 대표
def find(x):
    while team[x] != x:
        team[x] = team[team[x]]
        x = team[x]
    return x

# 묶음에서 가장 먼 두 쉼터와 그 거리
pair = [(0, i, i) for i in range(n + 1)]
crowd = [max(a[j], a[up[j]]) for j in range(n)]     # 산책로 양끝의 큰 밀집도
order = sorted(range(1, n), key=crowd.__getitem__)  # 한적한 산책로부터

best = None
answer = None
for j in order:
    p = find(j)
    q = find(up[j])

    # 합친 묶음에서 가장 먼 두 쉼터는 끝점 4개 중에 있어요
    one = pair[p]
    two = pair[q]
    win = one if one[0] >= two[0] else two
    for u in {one[1], one[2]}:
        for v in {two[1], two[2]}:
            d = dist(u, v)
            if d > win[0]:
                win = (d, u, v)
    team[q] = p
    pair[p] = win

    if best is None or win[0] - crowd[j] > best:
        best = win[0] - crowd[j]
        answer = win

print(answer[1], answer[2])
#! find(x) :: x번 쉼터가 들어 있는 묶음의 대표를 찾아요.
#! pair[p] :: 묶음에서 가장 먼 거리와 그 두 쉼터예요.
#! top :: 쉼터마다 큰길의 맨 위예요. 거리를 구할 때 큰길을 한 번에 건너뛰어요.
#! C++는 1칸, 2칸, 4칸…씩 올라가는 표를 만들어요. 파이썬에서는 표가 너무 커서, 큰길을 따라 건너뛰는 방법으로 바꿨어요.
#! 답이 여러 가지일 때는 C++ 풀이와 다른 두 쉼터가 나올 수 있어요. 만족도는 같아요.
