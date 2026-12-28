import sys
num = map(int, sys.stdin.buffer.read().split())

n = next(num)
q = next(num)
s = [0]                         # s[i] = 앞에서부터 i개의 합
for i in range(n):
    s.append(s[-1] + next(num))
best = [None] * (n + 1)         # best[len] = 길이가 len인 구간의 큰 합

# 점들의 테두리 a 뒤에 테두리 b를 이어 붙여요
# sign이 1이면 아래쪽 테두리, -1이면 위쪽 테두리
def join(a, b, sign):
    for k in range(len(b)):
        i = b[k]
        size = len(a)
        while len(a) >= 2:
            y = a[-1]
            z = a[-2]
            # 기울기가 알맞게 꺾이면 그대로, 아니면 가운데 점을 버려요
            if ((s[i] - s[y]) * (y - z) - (s[y] - s[z]) * (i - y)) * sign > 0:
                break
            a.pop()
        a.append(i)
        if k > 0 and len(a) > size:     # 버린 점이 없으면 나머지는 그대로 붙여요
            a += b[k + 1:]
            break
    return a

# l번부터 r번까지의 (아래쪽 테두리, 위쪽 테두리)를 돌려줘요
def solve(l, r):
    if l == r:
        return [l], [l]
    mid = (l + r) // 2
    L, up = solve(l, mid)               # 왼쪽 점들은 아래쪽 테두리
    down, R = solve(mid + 1, r)         # 오른쪽 점들은 위쪽 테두리

    # 가장 짧은 구간에서 시작해, 더 많이 늘어나는 쪽으로 넓혀요
    i = len(L) - 1
    j = 0
    end = len(R) - 1
    x = L[i]
    y = R[0]
    while True:
        value = s[y] - s[x]
        if best[y - x] is None or value > best[y - x]:
            best[y - x] = value
        if i == 0 and j == end:
            break
        if i == 0:
            right = True
        elif j == end:
            right = False
        else:
            y2 = R[j + 1]
            x2 = L[i - 1]
            right = (s[y2] - s[y]) * (x - x2) > (s[x] - s[x2]) * (y2 - y)
        if right:
            j += 1
            y = R[j]
        else:
            i -= 1
            x = L[i]
    return join(L, down, 1), join(up, R, -1)

solve(0, n)

# 길이별 점에서도 위쪽 테두리만 남겨요
h = []
for size in range(1, n + 1):
    if best[size] is None:
        continue
    while len(h) >= 2:
        y = h[-1]
        x = h[-2]
        if (best[y] - best[x]) * (size - y) > (best[size] - best[y]) * (y - x):
            break
        h.pop()
    h.append(size)

out = []
for i in range(q):
    x = next(num)
    # 다음 길이가 더 좋은 동안 오른쪽으로 (이분 탐색)
    lo = 0
    hi = len(h) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if best[h[mid]] + h[mid] * x < best[h[mid + 1]] + h[mid + 1] * x:
            lo = mid + 1
        else:
            hi = mid
    out.append(best[h[lo]] + h[lo] * x)
print("\n".join(map(str, out)))
#! best[len] :: 길이가 len인 구간의 큰 합이에요. 답이 될 수 없는 길이는 비어 있을 수도 있어요.
#! solve(l, r) :: 반으로 나눠서 풀고, 두 쪽에 걸친 구간을 찾아요.
#! join(a, b, sign) :: 두 테두리를 하나로 이어요. C++는 모든 점을 다시 보지만, 여기서는 테두리 점만 봐요.
