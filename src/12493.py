import sys
import gc
from bisect import bisect_right

gc.disable()        # 메모리 자동 정리를 끄면 더 빨라요

def main():
    num = list(map(int, sys.stdin.buffer.read().split()))
    n = num[0]
    d = num[1]
    answer = [n - i for i in range(n)]      # 나와 내 뒤의 모든 발판

    # 위쪽으로 놓치는 발판 수를 answer에서 빼요
    def solve(x, order):
        # 1. 뒤에서부터 다음 최고 발판을 찾아요
        # 가로를 d칸씩 방으로 나누면, 갈 수 있는 더 높은 발판은 내 방이나 다음 방에 있어요
        up = [n] * n                        # 다음 최고 발판 (없으면 n)
        big = {}        # 방마다: 앞쪽일수록 낮은 발판만 남긴 번호들
        low = {}        # 방마다: 앞쪽일수록 높은 발판만 남긴 (위치, 번호)
        for i in range(n - 1, -1, -1):
            h = x[i]
            room = h // d

            # 내 방에서: 나보다 높은 첫 발판
            if room in big:
                st = big[room]
                while st and x[st[-1]] <= h:
                    st.pop()
                best = st[-1] if st else n
                st.append(i)
            else:
                big[room] = [i]
                best = n

            # 다음 방에서: h + d보다 높지 않은 첫 발판
            if room + 1 in low:
                place, who = low[room + 1]
                k = bisect_right(place, h + d)
                if k > 0 and who[k - 1] < best:
                    best = who[k - 1]
            up[i] = best

            # 다음 방으로 쓰일 때를 위해 나를 넣어요
            if room in low:
                place, who = low[room]
                while place and place[-1] >= h:
                    place.pop()
                    who.pop()
                place.append(h)
                who.append(i)
            else:
                low[room] = ([h], [i])

        # 2. i와 up[i] 사이에서 너무 높은 발판의 수를 세요
        # 높은 발판부터 보면서, 갈 수 있는 곳보다 더 높은 발판만 표에 넣어요
        tree = [0] * (n + 1)                # 개수를 세는 표 (펜윅 트리)
        skip = [0] * n
        last = n - 1
        for i in reversed(order):
            limit = x[i] + d
            while x[order[last]] > limit:
                k = order[last] + 1
                last -= 1
                while k <= n:
                    tree[k] += 1
                    k += k & -k
            c = 0
            r = up[i]
            l = i + 1
            while r > l:                    # up[i] 앞까지의 개수에서
                c += tree[r]
                r &= r - 1
            while l > r:                    # i까지의 개수를 빼요
                c -= tree[l]
                l &= l - 1
            skip[i] = c

        # 3. 뒤에서부터 모두 더해요
        above = [0] * (n + 1)               # 너무 높아서 못 가는 발판 수
        for i in range(n - 1, -1, -1):
            above[i] = skip[i] + above[up[i]]
            answer[i] -= above[i]

    x = num[2:]
    order = sorted(range(n), key=x.__getitem__)     # 왼쪽 발판부터
    solve(x, order)                         # 너무 높은 발판 빼기
    order.reverse()
    solve([-h for h in x], order)           # 뒤집어서 너무 낮은 발판 빼기
    print(*answer)

main()
#! up[i] :: 다음 최고 발판이에요. 없으면 n이에요.
#! big, low :: 방마다 쓸모 있는 발판만 남겨 둔 스택이에요.
#! skip[i] :: i와 다음 최고 발판 사이에 있는 너무 높은 발판 수예요.
#! above[i] :: i번에서 출발했을 때 너무 높아서 못 가는 발판 수예요.
#! C++는 큰 표에서 다음 최고 발판을 찾아요. 파이썬은 발판을 <b>d칸짜리 방</b>으로 나누고, 두 방만 살펴봐서 더 빨라요.
#! gc.disable() :: 파이썬은 일하는 중간에 안 쓰는 메모리를 치워요. 짧은 프로그램이라 꺼 두어도 괜찮아요.
