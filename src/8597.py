import sys
import gc
from bisect import bisect_left
from itertools import accumulate, repeat
from operator import sub

gc.disable()        # 메모리 자동 정리를 끄면 더 빨라요

def main():
    num = list(map(int, sys.stdin.buffer.read().split()))
    n = num[0]
    s = [0] + list(accumulate(num[2:n + 2]))        # s[i] = 앞에서부터 i개의 합
    best = [None] * (n + 1)     # best[len] = 길이가 len인 구간의 큰 합

    # 짧은 길이는 모든 구간을 한꺼번에 빼서 바로 구해요
    SMALL = 8
    for size in range(1, min(SMALL, n) + 1):
        best[size] = max(map(sub, s[size:], s))

    # 테두리 a 뒤에 점들 b를 하나씩 붙여요. b도 테두리면 same이 True
    def join_low(a, b, same):               # 아래쪽 테두리
        for k in range(len(b)):
            i = b[k]
            size = len(a)
            while len(a) >= 2:
                y = a[-1]
                z = a[-2]
                if (s[i] - s[y]) * (y - z) > (s[y] - s[z]) * (i - y):
                    break
                a.pop()                     # 알맞게 꺾이지 않으면 버려요
            a.append(i)
            if same and k > 0 and len(a) > size:
                a += b[k + 1:]              # 버린 점이 없으면 나머지는 그대로
                break
        return a

    def join_high(a, b, same):              # 위쪽 테두리
        for k in range(len(b)):
            i = b[k]
            size = len(a)
            while len(a) >= 2:
                y = a[-1]
                z = a[-2]
                if (s[i] - s[y]) * (y - z) < (s[y] - s[z]) * (i - y):
                    break
                a.pop()
            a.append(i)
            if same and k > 0 and len(a) > size:
                a += b[k + 1:]
                break
        return a

    # l번부터 r번까지의 (아래쪽 테두리, 위쪽 테두리)를 돌려줘요
    def solve(l, r):
        if r - l <= SMALL:                  # 짧은 구간은 위에서 벌써 구했어요
            # 다음 수가 더 커지는 점은 아래쪽, 더 작아지는 점은 위쪽에만 쓸모 있어요
            low = [i for i in range(l + 1, r) if num[i + 1] < num[i + 2]]
            high = [i for i in range(l + 1, r) if num[i + 1] > num[i + 2]]
            if l < r:
                low.append(r)
                high.append(r)
            return join_low([l], low, False), join_high([l], high, False)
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
            old = best[y - x]
            if old is None or value > old:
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
        return join_low(L, down, True), join_high(up, R, True)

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

    # turn[k]: X가 이 수보다 크면 k번보다 다음 길이가 더 좋아요
    turn = []
    for k in range(len(h) - 1):
        a = h[k]
        b = h[k + 1]
        turn.append((best[a] - best[b]) // (b - a))

    # 질문마다 가장 좋은 길이를 이분 탐색으로 한꺼번에 찾기
    xs = num[n + 2:]
    total = [best[size] for size in h]
    where = map(bisect_left, repeat(turn), xs)
    print("\n".join([str(total[k] + h[k] * x) for k, x in zip(where, xs)]))

main()
#! best[len] :: 길이가 len인 구간의 큰 합이에요. 답이 될 수 없는 길이는 비어 있을 수도 있어요.
#! max(map(sub, …)) :: 길이가 같은 구간들의 합을 한꺼번에 구해서 가장 큰 것을 골라요.
#! turn :: 더 긴 길이가 더 좋아지기 시작하는 X들이에요. 미리 구해 두면 질문마다 이분 탐색 한 번이면 돼요.
#! solve(l, r) :: 반으로 나눠서 풀고, 두 쪽에 걸친 구간을 찾아요.
#! C++는 점이 하나 남을 때까지 나누고 모든 점을 다시 봐요. 파이썬은 짧은 길이를 먼저 구해서 덜 나누고, 테두리 점만 봐서 더 빨라요.
#! gc.disable() :: 파이썬은 일하는 중간에 안 쓰는 메모리를 치워요. 짧은 프로그램이라 꺼 두어도 괜찮아요.
