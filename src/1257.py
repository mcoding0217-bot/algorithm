import sys
from bisect import bisect_left
num = map(int, sys.stdin.buffer.read().split())

n = next(num)
wire = [(next(num), next(num)) for i in range(n)]   # (A 위치, B 위치)
wire.sort()                     # A 위치 순서로 줄 세우기

last = []       # last[k]: 길이 k + 1인 줄의 가장 작은 끝 번호
place = []      # 각 전깃줄이 몇 번째 자리에 들어갔는지
for a, b in wire:
    p = bisect_left(last, b)    # b보다 크거나 같은 첫 자리 (이분 탐색)
    if p == len(last):
        last.append(b)          # 맨 뒤에 붙이기
    else:
        last[p] = b             # 더 작은 번호로 바꾸기
    place.append(p)

# 뒤에서부터 거꾸로 보며 남길 전깃줄 고르기
keep = [False] * n
need = len(last) - 1
for i in range(n - 1, -1, -1):
    if place[i] == need:
        keep[i] = True
        need -= 1

print(n - len(last))
for i in range(n):
    if not keep[i]:
        print(wire[i][0])
#! last :: 길이마다 가장 작은 끝 번호를 적은 리스트예요.
#! place :: 전깃줄마다 들어간 자리예요.
#! bisect_left :: 들어갈 자리를 이분 탐색으로 빨리 찾아 줘요. C++의 <code>lower_bound</code>와 같아요.
