import sys

def main():
    num = list(map(int, sys.stdin.buffer.read().split()))
    n = num[0]
    q = num[1]
    road = [[] for i in range(n + 1)]
    for i in range(2, 3 * n - 1, 3):
        u = num[i]
        v = num[i + 1]
        w = num[i + 2]
        road[u].append((v, w))
        road[v].append((u, w))

    # 1번에서 가까운 순서로 모든 센터를 방문해요
    parent = [0] * (n + 1)
    dist = [0] * (n + 1)        # 1번에서의 거리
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
    total = dist[n]             # 1번~N번 길의 길이

    # place[v]: 1번~N번 길의 어느 곳으로 이어지나
    place = [0] * (n + 1)
    for v in order:
        place[v] = dist[v] if on_path[v] else place[parent[v]]

    # 일마다 (왼쪽 끝, 오른쪽 끝, 로봇이 오면 1, 떠나면 -1)
    robot = [None]
    i = 3 * n - 1
    for j in range(q):
        if num[i] == 1:
            a = num[i + 1]
            p = place[a]
            b = num[i + 2] - (dist[a] - p)      # 길까지 가고 남은 힘
            if b > 0:
                robot.append((max(0, p - b), min(total, p + b), 1))
            else:
                robot.append((0, 0, 1))
            i += 3
        else:
            l, r, sign = robot[num[i + 1]]
            robot.append((l, r, -1))
            i += 2

    # 끝점들을 모아 작은 등수로 바꿔요
    xs = {0, total}
    for l, r, sign in robot[1:]:
        xs.add(l)
        xs.add(r)
    xs = sorted(xs)
    index = dict(zip(xs, range(len(xs))))
    size = len(xs) - 1          # 끝점 사이 칸의 수

    base = 1
    while base < size + 1:
        base *= 2
    # 칸의 값 = -(덮은 로봇 수). 가장 큰 값이 0보다 작으면 빈틈이 없어요
    # gap[p] = 오른쪽 절반의 가장 큰 값 - 왼쪽 절반의 가장 큰 값
    top = [0] * (2 * base)
    gap = [0] * base
    for i in range(size, base):             # 쓰지 않는 칸은 아주 작은 값
        top[base + i] = -10 ** 9
    for i in range(base - 1, 0, -1):
        gap[i] = top[2 * i + 1] - top[2 * i]
        top[i] = max(top[2 * i], top[2 * i + 1])
    best = top[1]               # 전체에서 가장 큰 값

    out = []
    for l, r, sign in robot[1:]:
        if l < r:
            # l부터 끝까지 -sign, r부터 끝까지 +sign
            for p, d in ((base + index[l], -sign), (base + index[r], sign)):
                up = d                      # 가장 큰 값이 바뀐 만큼
                while p > 1:
                    if p % 2 == 0:          # 왼쪽이면 오른쪽 절반은 모두 d만큼 바뀌어요
                        p //= 2
                        if up != d:
                            g = gap[p]
                            gap[p] = g + d
                            if d > 0:
                                if g >= 0:
                                    up = d
                            elif g > 0:
                                up = d
                    else:                   # 오른쪽이면 왼쪽 절반은 그대로예요
                        p //= 2
                        if up:
                            g = gap[p]
                            gap[p] = g + d
                            if d > 0:
                                if g < 0:
                                    up = 0
                            elif g <= 0:
                                up = 0
                best += up
        out.append("YES" if best < 0 else "NO")
    print("\n".join(out))

main()
#! place[v] :: v번 센터가 길의 어느 곳으로 나오는지예요.
#! gap[p] :: 오른쪽 절반과 왼쪽 절반의 가장 큰 값이 얼마나 다른지예요. 차이만 적으면 고칠 곳이 적어요.
#! best :: 0보다 작으면 모든 칸이 덮였다는 뜻이에요.
#! C++는 구간을 나눠 덮인 길이를 구해요. 파이썬은 구간의 <b>시작과 끝, 두 곳만</b> 고치고 빈틈이 있는지만 봐서 더 빨라요.
