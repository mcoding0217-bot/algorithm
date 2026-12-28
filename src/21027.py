import sys
from collections import deque
num = map(int, sys.stdin.buffer.read().split())

n = next(num)
likes = [[]]                            # likes[i] = i번 학생이 좋아하는 간식들
fans = [[] for s in range(n + 1)]       # fans[s] = s번 간식을 좋아하는 학생들
remain = [0]                            # 남은 간식 중 내가 좋아하는 것의 개수
for i in range(1, n + 1):
    c = next(num)
    snacks = [next(num) for j in range(c)]
    likes.append(snacks)
    remain.append(c)
    for s in snacks:
        fans[s].append(i)

# 좋아하는 간식이 딱 1개 남은 학생을 줄 세워요
q = deque()
for i in range(1, n + 1):
    if remain[i] == 1:
        q.append(i)

taken = [False] * (n + 1)               # 이미 가져간 간식인가?
order = []
while q:
    i = q.popleft()
    if remain[i] != 1:                  # 간식을 빼앗겼어요 -> 불가능
        break
    order.append(i)
    for s in likes[i]:
        if taken[s]:
            continue
        taken[s] = True                 # 이 간식을 가져가요
        for f in fans[s]:
            remain[f] -= 1
            if remain[f] == 1:
                q.append(f)

if len(order) < n:
    print(-1)
else:
    print(*order)
#! remain[i] :: 남은 간식 중 i번 학생이 좋아하는 것의 개수예요.
#! fans[s] :: s번 간식을 좋아하는 학생들이에요.
#! deque :: 앞에서 빨리 꺼낼 수 있는 줄이에요. C++의 <code>queue</code>와 같아요.
