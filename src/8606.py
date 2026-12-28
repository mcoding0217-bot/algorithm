import sys
num = map(int, sys.stdin.buffer.read().split())

n = next(num)
m = next(num)
u = []
v = []
road = [set() for i in range(n)]        # road[x] = x와 도로로 이어진 건물들
for i in range(m):
    a = next(num) - 1
    b = next(num) - 1
    u.append(a)
    v.append(b)
    road[a].add(b)
    road[b].add(a)

# 1. 마지막 날: 모든 도로가 1원이에요. 건물마다 BFS를 해요
d = []                                  # d[a][b] = a에서 b까지 가장 적은 통행료
total = 0
for s in range(n):
    row = [0] * n
    left = set(range(n))                # 아직 못 간 건물들
    left.remove(s)
    line = [s]
    for x in line:
        near = road[x] & left           # 이웃 중에서 아직 못 간 곳
        left -= near
        for y in near:
            row[y] = row[x] + 1
            line.append(y)
    d.append(row)
    total += sum(row)

# 2. 시간을 거꾸로! 도로를 하나씩 무료로 되돌려요
answer = [0] * m
for i in range(m - 1, -1, -1):
    answer[i] = total
    p = d[u[i]][:]
    q = d[v[i]][:]
    if p[v[i]] == 0:                    # 벌써 무료로 오갈 수 있어요
        continue

    # p에 더 가까운 건물과 q에 더 가까운 건물 사이만 싸질 수 있어요
    near_p = [a for a in range(n) if p[a] < q[a]]
    near_q = [(b, q[b] + 1) for b in range(n) if q[b] < p[b]]
    for a in near_p:
        row = d[a]
        k = p[a]
        # 이 도로를 꼭 지나던 길은 1원 싸져요
        for b in [b for b, c in near_q if row[b] == k + c]:
            row[b] -= 1
            d[b][a] -= 1
            total -= 2                  # 가는 길과 오는 길

for x in answer:
    print(x)
#! d[a][b] :: a번에서 b번까지 가는 가장 적은 통행료예요.
#! road[x] & left :: 두 집합에 모두 있는 것만 골라요. 이웃 중에서 아직 못 간 건물이에요.
#! near_p, near_q :: 도로의 양쪽 끝 중 한쪽에 더 가까운 건물들이에요.
#! C++는 모든 두 건물을 다시 계산해요. 파이썬은 값이 바뀔 수 있는 건물만 골라서 봐요.
