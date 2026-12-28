import sys
from heapq import heappush, heappop
num = map(int, sys.stdin.buffer.read().split())

n = next(num)
p = next(num)

box = []                # 가장 약한 허수아비가 맨 위에 오는 상자
total = 0               # 상자 속 방어력의 합
out = []
for a in num:
    heappush(box, a)
    total += a

    # 가장 약한 것을 빼도 화살을 막을 수 있으면 빼요
    while total - box[0] >= p:
        total -= heappop(box)

    out.append(len(box) if total >= p else -1)

print(*out)
#! box :: 넣으면 가장 작은 수가 언제나 <code>box[0]</code>에 오는 상자예요. C++의 <code>priority_queue</code>와 같은 일을 해요.
#! total :: 상자 속 방어력의 합이에요.
