import sys
import random
num = map(int, sys.stdin.buffer.read().split())

n = next(num)
m = next(num)

# g번 틈은 g번 칸과 g+1번 칸 사이예요
# lo, hi는 그 틈에서 닿는 가장 왼쪽 틈과 오른쪽 틈이에요
lo = list(range(n + 1))
hi = list(range(n + 1))
for i in range(m):
    x = next(num)
    y = next(num)
    if y < x:                           # 왼쪽 점프는 Alice가 써요
        if x < n:
            lo[x] = min(lo[x], y)
    elif x > 1:                         # 오른쪽 점프는 Bob이 써요
        hi[x - 1] = max(hi[x - 1], y - 1)

# 틈마다 더 넓어지지 않을 때까지 넓혀요. 순서를 섞으면 빨라요
order = list(range(1, n))
random.shuffle(order)
done = [False] * (n + 1)
for g in order:
    l = r = g                           # 지금까지 살펴본 범위
    a = lo[g]                           # 가야 할 왼쪽 끝
    b = hi[g]                           # 가야 할 오른쪽 끝
    while a < l or r < b:
        if a < l:
            l -= 1
            e = l
        else:
            r += 1
            e = r
        if lo[e] < a:
            a = lo[e]
        if hi[e] > b:
            b = hi[e]
        if done[e]:                     # 이미 구한 틈이면 그 범위를 건너뛰어요
            if lo[e] < l:
                l = lo[e]
            if hi[e] > r:
                r = hi[e]
    lo[g] = l
    hi[g] = r
    done[g] = True

# 2의 거듭제곱 길이 구간의 최솟값, 최댓값
low = [lo]
high = [hi]
size = 1
while size * 2 <= n:
    low.append(list(map(min, low[-1], low[-1][size:])))
    high.append(list(map(max, high[-1], high[-1][size:])))
    size *= 2

out = []
q = next(num)
for i in range(q):
    a = next(num)
    b = next(num)
    c = next(num)
    d = next(num)
    k = (b - a).bit_length() - 1        # 틈 a부터 b-1까지
    e = b - (1 << k)
    left = min(low[k][a], low[k][e])            # Alice가 갈 수 있는 가장 왼쪽 칸
    right = max(high[k][a], high[k][e]) + 1     # Bob이 갈 수 있는 가장 오른쪽 칸
    out.append("YES" if left <= c and d <= right else "NO")
print("\n".join(out))
#! lo[g], hi[g] :: g번 틈에서 닿는 가장 왼쪽 틈과 오른쪽 틈이에요.
#! done[g] :: 끝까지 넓힌 틈이면 True예요.
#! low, high :: 구간의 최솟값과 최댓값을 빨리 찾는 표예요.
#! C++는 모든 틈을 1번, 2번, 4번…씩 한꺼번에 넓혀요. 파이썬에서는 표를 여러 번 만드는 것이 느려서, 틈을 하나씩 끝까지 넓혀요. 이미 구한 틈은 건너뛰어요.
