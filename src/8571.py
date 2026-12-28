import sys
def main():
    num = map(int, sys.stdin.buffer.read().split())

    n = next(num)
    q = next(num)
    road = [[] for i in range(n + 1)]
    for i in range(n - 1):
        u = next(num)
        v = next(num)
        w = next(num)
        road[u].append((v, w))
        road[v].append((u, w))

    # 1번에서 가까운 순서로 모든 센터를 방문해요
    parent = [0] * (n + 1)
    dist = [0] * (n + 1)            # 1번에서의 거리
    order = [1]
    for u in order:
        for v, w in road[u]:
            if v != parent[u]:
                parent[v] = u
                dist[v] = dist[u] + w
                order.append(v)
    on_path = [False] * (n + 1)
    v = n
    while v != 0:
        on_path[v] = True
        v = parent[v]
    total = dist[n]                 # 1번~N번 길의 길이

    place = [0] * (n + 1)           # 1번~N번 길의 어느 곳으로 이어지나
    away = [0] * (n + 1)            # 그 길에서 얼마나 떨어져 있나
    for v in order:
        if on_path[v]:
            place[v] = dist[v]
        else:
            p = parent[v]
            place[v] = place[p]
            away[v] = away[p] + dist[v] - dist[p]

    robot = [None]                  # 일마다 (왼쪽 끝, 오른쪽 끝, +1 또는 -1)
    for j in range(q):
        if next(num) == 1:
            a = next(num)
            b = next(num) - away[a]         # 길까지 가고 남은 힘
            if b > 0:
                robot.append((max(0, place[a] - b), min(total, place[a] + b), 1))
            else:
                robot.append((0, 0, 1))
        else:
            l, r, sign = robot[next(num)]
            robot.append((l, r, -1))

    # 끝점들을 모아 작은 등수로 바꿔요
    xs = {0, total}
    for l, r, sign in robot[1:]:
        xs.add(l)
        xs.add(r)
    index = {}
    for x in sorted(xs):
        index[x] = len(index)
    size = len(xs) - 1              # 끝점 사이 칸의 수

    base = 1
    while base < size + 2:
        base *= 2
    cover = [0] * (4 * base)        # 이 칸을 통째로 덮은 로봇 수
    full = [False] * (4 * base)     # 이 칸에 빈틈이 없으면 True
    for i in range(base):
        if i == 0 or i > size:      # 쓰지 않는 칸은 처음부터 True
            full[base + i] = True
    for i in range(base - 1, 0, -1):
        full[i] = full[2 * i] and full[2 * i + 1]

    out = []
    for l, r, sign in robot[1:]:
        if l < r:
            # 구간 바로 바깥의 두 칸에서 위로 올라가며 고쳐요
            a = base + index[l]
            b = base + index[r] + 1
            while a ^ b != 1:
                if a % 2 == 0:
                    c = a + 1
                    cover[c] += sign
                    full[c] = cover[c] > 0 or (full[2 * c] and full[2 * c + 1])
                if b % 2 == 1:
                    c = b - 1
                    cover[c] += sign
                    full[c] = cover[c] > 0 or (full[2 * c] and full[2 * c + 1])
                a //= 2
                b //= 2
                full[a] = cover[a] > 0 or (full[2 * a] and full[2 * a + 1])
                full[b] = cover[b] > 0 or (full[2 * b] and full[2 * b + 1])
            while a > 1:
                a //= 2
                full[a] = cover[a] > 0 or (full[2 * a] and full[2 * a + 1])
        out.append("YES" if full[1] else "NO")
    print("\n".join(out))

main()
#! place[v], away[v] :: v번 센터가 길의 어느 곳으로 나오는지, 길에서 얼마나 떨어져 있는지예요.
#! cover :: 그 칸을 통째로 덮은 로봇 수예요.
#! full :: 그 칸에 빈틈이 없으면 True예요. <code>full[1]</code>이 길 전체예요.
#! C++는 덮인 길이를 재귀로 구해요. 파이썬은 빈틈이 있는지만 보고, 재귀 대신 아래에서 위로 올라가서 더 빨라요.
#! main() :: 모든 일을 함수 하나에 넣었어요. 파이썬은 함수 안에서 더 빨리 돌아요.
