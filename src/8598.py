import sys
from heapq import heappush, heappop
num = map(int, sys.stdin.buffer.read().split())

n = next(num)
k = next(num)
parent = [0, 0]
w = [0, 0]
for i in range(2, n + 1):
    parent.append(next(num))
    w.append(next(num))

# 도시마다 도로를 하나 더 허락할 때 늘어나는 돈들을 모아요
# 같은 돈을 큰 것부터 꺼내는 상자와 작은 것부터 꺼내는 상자에 모두 넣어요
big_box = [[] for i in range(n + 1)]
small_box = [[] for i in range(n + 1)]
count = [0] * (n + 1)           # 상자에 든 돈의 개수
total = [0] * (n + 1)           # 상자에 든 돈의 합
alive = []                      # alive[번호] = 아직 안 꺼낸 돈이면 True

def push(x, v):
    heappush(big_box[x], (-v, len(alive)))
    heappush(small_box[x], (v, len(alive)))
    alive.append(True)
    count[x] += 1
    total[x] += v

def pop(x, box):                # 한쪽 상자에서 꺼내고, 꺼냈다고 표시해요
    v, id = heappop(box[x])
    while not alive[id]:        # 다른 쪽에서 이미 꺼낸 돈은 건너뛰기
        v, id = heappop(box[x])
    alive[id] = False
    v = abs(v)
    count[x] -= 1
    total[x] -= v
    return v

# y를 x에 합쳐요. 언제나 짧은 쪽을 긴 쪽에 합쳐요
def join(x, y):
    if count[x] < count[y]:
        for t in (big_box, small_box, count, total):
            t[x], t[y] = t[y], t[x]
    a = count[x]
    b = count[y]

    # 큰 수부터 1번, 2번...
    small = [0] + sorted([v for v, id in small_box[y] if alive[id]], reverse=True)
    big = [0] + [pop(x, big_box) for i in range(b)]
    # 상대 때문에 줄어들 뒤쪽 수 (작은 것부터)
    tail = [pop(x, small_box) for i in range(a - max(b + 1, k + 1 - b) + 1)]

    made = []
    for i in range(1, b + 1):
        other = k + 1 - i               # 상대가 양보할 자리
        if i < other:
            made.append(big[i] + small[i])
        elif i == other:
            made.append(max(big[i], small[i]))
        else:
            made.append(max(big[i] - small[other], small[i] - big[other]))
    for i in range(len(tail)):
        made.append(tail[i] - small[k + 1 - (a - i)])

    for v in made:
        if v > 0:
            push(x, v)
    big_box[y] = small_box[y] = None    # 다 쓴 상자는 비워요

# 번호가 큰 도시부터 보면 아래쪽 도시가 먼저 끝나요
answer = [0] * (n + 1)
for i in range(n, 1, -1):
    answer[i] = total[i]
    push(i, w[i])                       # 위로 가는 도로를 넣어요
    if count[i] > k:                    # K개가 넘으면 가장 작은 것을 버려요
        pop(i, small_box)
    join(parent[i], i)
answer[1] = total[1]
print("\n".join(map(str, answer[1:])))
#! big_box, small_box :: 큰 돈부터, 작은 돈부터 꺼내는 상자예요. 같은 돈을 양쪽에 모두 넣어요.
#! alive :: 한쪽에서 꺼낸 돈을 다른 쪽에서 또 꺼내지 않게 표시해요.
#! C++의 <code>multiset</code>이 파이썬에는 없어서, 상자(<code>heapq</code>) 두 개로 같은 일을 해요.
