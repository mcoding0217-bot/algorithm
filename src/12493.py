import sys
from bisect import bisect_right
num = map(int, sys.stdin.buffer.read().split())

n = next(num)
d = next(num)
x = [next(num) for i in range(n)]
answer = [n - i for i in range(n)]      # 나와 내 뒤의 모든 발판

SIZE = 1
while SIZE < n + 2:
    SIZE *= 2

# 위쪽으로 놓치는 발판 수를 answer에서 빼요
def solve(x):
    v = sorted(x)
    me = [bisect_right(v, h) for h in x]            # 내 순위
    end = [bisect_right(v, h + d) for h in x]       # 갈 수 있는 끝 순위

    # 1. 뒤에서부터 다음 최고 발판을 찾아요
    seg = [n] * (2 * SIZE)                  # 구간에서 가장 작은 번호를 찾는 표
    up = [n] * n                            # 다음 최고 발판 (없으면 n)
    later = [[] for i in range(n + 1)]
    for i in range(n - 1, -1, -1):
        # 순위 me + 1부터 end까지에서 가장 작은 번호 찾기
        best = n
        l = me[i] + 1 + SIZE
        r = end[i] + 1 + SIZE
        while l < r:
            if l & 1:
                if seg[l] < best:
                    best = seg[l]
                l += 1
            if r & 1:
                r -= 1
                if seg[r] < best:
                    best = seg[r]
            l >>= 1
            r >>= 1
        up[i] = best
        later[best].append(i)
        p = me[i] + SIZE
        while p > 0:                        # 지금 번호가 언제나 가장 작아요
            seg[p] = i
            p >>= 1

    # 2. 뒤에서부터 못 가는 발판 수를 세요
    tree = [0] * (n + 1)                    # 개수를 세는 표 (펜윅 트리)
    above = [0] * (n + 1)                   # 너무 높아서 못 가는 발판 수
    for i in range(n - 1, -1, -1):
        # i와 up[i] 사이에서 너무 높은 발판 수 = (i 뒤 전체) - (up[i]부터 뒤)
        c = above[i] + above[up[i]]
        k = end[i] + 1
        while k <= n:
            c += tree[k]
            k += k & -k
        above[i] = c
        answer[i] -= c

        k = me[i]                           # 내 발판을 표에 넣기
        while k > 0:
            tree[k] += 1
            k -= k & -k

        for p in later[i]:                  # up[p]가 i인 발판들의 뺄 수
            c = 0
            k = end[p] + 1
            while k <= n:
                c += tree[k]
                k += k & -k
            above[p] = -c

solve(x)                        # 너무 높은 발판 빼기
solve([-h for h in x])          # 뒤집어서 너무 낮은 발판 빼기
print(*answer)
#! up[i] :: 다음 최고 발판이에요. 없으면 n이에요.
#! above[i] :: i번에서 출발했을 때 너무 높아서 못 가는 발판 수예요.
#! seg, tree :: 가장 작은 번호를 찾는 표와 개수를 세는 표예요.
