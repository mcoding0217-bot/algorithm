import sys
from heapq import heappush, heappop
num = map(int, sys.stdin.buffer.read().split())

n = next(num)
m = next(num)
q = next(num)
INF = 2 * 10 ** 18

power = [0] * (n + 1)           # 이 방에서 이길 수 있는 가장 큰 k
total = [0] * (n + 1)           # 힘이 정해진 방으로 가는 통로 개수
done = [False] * (n + 1)        # 힘이 정해졌나?
box = []                        # 힘이 큰 방부터 꺼내요 (음수로 바꿔 넣기)
for i in range(1, n + 1):
    if next(num) == 1:          # 출구는 k가 얼마든 이겨요
        power[i] = INF
        heappush(box, (-INF, i))

road = [[] for i in range(n + 1)]       # (이웃 방, 통로 개수)
for i in range(m):
    a = next(num)
    b = next(num)
    c = next(num)
    road[a].append((b, c))
    road[b].append((a, c))

while box:
    k, y = heappop(box)
    if done[y]:
        continue
    done[y] = True              # y번 방의 힘 확정!
    for x, c in road[y]:
        if done[x]:
            continue
        total[x] += c           # 좋은 통로가 늘었어요
        k = min(power[y], total[x])
        if k > power[x]:
            power[x] = k
            heappush(box, (-k, x))

out = []
for i in range(q):
    s = next(num)
    k = next(num)
    out.append("YES" if k <= power[s] else "NO")
print("\n".join(out))
#! power[i] :: i번 방에서 이길 수 있는 가장 큰 k예요.
#! box :: 힘이 큰 방부터 꺼내는 상자예요. 파이썬의 <code>heapq</code>는 작은 수부터 꺼내서, 음수로 바꾸어 넣어요.
