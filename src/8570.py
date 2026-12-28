import sys
from heapq import heappush, heappop
num = map(int, sys.stdin.buffer.read().split())

n = next(num)
m = next(num)
road = [[] for i in range(n + 1)]
for i in range(m):
    x = next(num)
    y = next(num)
    road[x].append((y, next(num)))
window = [0] + [next(num) for i in range(n)]
a = next(num)
b = next(num)

INF = 10 ** 18
dist = [INF] * (n + 1)          # 눈을 감은 뒤 몇 초 만에 갈 수 있나
safe = [False] * (n + 1)
safe[1] = True
start = [1]                     # 이번에 새로 출발하는 안전한 건물
rounds = 0
answer = -1

while start:
    # 안전한 건물에서 0초에 출발하는 다익스트라
    box = []
    for s in start:
        dist[s] = 0
        heappush(box, (0, s))
    start = []

    while box:
        now, u = heappop(box)
        if now > dist[u]:
            continue
        if window[u] == 0 and not safe[u]:
            safe[u] = True              # 창문이 없으니 숨을 수 있어요
            start.append(u)             # 다음번에는 여기서 출발해요
        for v, time in road[u]:
            t = now + time
            if t <= a and t < dist[v]:  # 눈을 뜨기 전에 도착해야 해요
                dist[v] = t
                heappush(box, (t, v))

    if dist[n] <= a:
        answer = rounds * (a + b) + dist[n]
        break
    rounds += 1

print(answer)
#! dist[v] :: 술래가 눈을 감은 뒤 v번 건물까지 가는 가장 짧은 시간이에요.
#! safe[u] :: 숨을 수 있다고 알아낸 건물이면 True예요.
#! rounds :: 술래가 눈을 감았다 뜬 횟수예요.
