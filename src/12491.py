import sys
from bisect import bisect_left, bisect_right
from itertools import repeat
from operator import sub

def main():
    num = list(map(int, sys.stdin.buffer.read().split()))
    n, k1, k2 = num[:3]
    x = num[3::2]               # 집의 위치
    s = num[4::2]               # 학교

    # 줄 세운 위치 line에서, 사람마다 거리 k 이하인 사람 수를 세요 (나도 들어가요)
    def count_near(line, k):
        first = map(bisect_left, repeat(line), [p - k for p in line])
        last = map(bisect_right, repeat(line), [p + k for p in line])
        return map(sub, last, first)

    # 1. 학교를 따지지 않고 거리 K2 이하를 모두 세요
    # (위치, 번호)를 수 하나로 합쳐서 줄 세우면 더 빨라요
    ONE = 1 << 20
    pack = sorted([a * ONE + i for i, a in enumerate(x)])
    order = [v % ONE for v in pack]                     # 집 순서로 줄 세운 번호
    near = count_near([v // ONE for v in pack], k2)
    answer = [0] * n
    for i, c in zip(order, near):
        answer[i] = c

    # 2. 같은 학교끼리는 K2로 센 것을 빼고 K1으로 다시 세요
    # 학교마다 아주 멀리 떼어 놓으면, 다른 학교 학생은 저절로 세지 않아요
    FAR = max(x) + max(k1, k2) + 1
    pack = sorted([(b * FAR + a) * ONE + i for i, (a, b) in enumerate(zip(x, s))])
    order = [v % ONE for v in pack]
    line = [v // ONE for v in pack]
    minus = count_near(line, k2)
    plus = count_near(line, k1)
    for i, a, b in zip(order, minus, plus):
        answer[i] += b - a - 1                          # 나는 빼요

    print(*answer)

main()
#! count_near(line, k) :: 줄 세운 위치에서 거리 k 이하인 사람을 세요.
#! map(bisect_left, …) :: 모든 사람의 왼쪽 끝을 이분 탐색으로 한꺼번에 찾아요.
#! pack :: 위치와 번호를 수 하나로 합쳐 줄 세운 리스트예요. 나머지로 번호를, 몫으로 위치를 다시 꺼내요.
#! FAR :: 학교 사이를 떼어 놓는 거리예요. K1, K2보다 멀어서 다른 학교와 섞이지 않아요.
#! C++는 왼쪽 끝과 오른쪽 끝을 한 칸씩 옮겨요. 파이썬은 for로 옮기는 것보다 <code>bisect</code>에 한꺼번에 맡기는 것이 더 빨라요.
