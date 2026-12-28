import sys
num = map(int, sys.stdin.buffer.read().split())

n = next(num)
m = next(num)
k = next(num)
board = [[next(num) for c in range(m)] for r in range(n)]

# r행의 짝이 될 열 찾기 (이분 매칭)
def match(r):
    global left
    visited_row[r] = True
    while True:
        can = big[r] & left             # 갈 수 있고 아직 안 본 열들
        if can == 0:
            return False
        bit = can & -can                # 그중 맨 앞의 열 하나
        left -= bit                     # 봤다고 표시
        c = bit.bit_length() - 1
        if row_of[c] == -1 or match(row_of[c]):
            row_of[c] = r
            return True

# value보다 큰 칸을 행과 열 k개 이하로 모두 가릴 수 있을까?
def possible(value):
    global big, row_of, visited_row, left
    big = []                            # 행마다 value보다 큰 칸이 있는 열들
    for row in board:
        bits = 0
        for c in range(m):
            if row[c] > value:
                bits += 1 << c          # c번 전구 켜기
        big.append(bits)
    row_of = [-1] * m                   # c열과 짝이 된 행 (-1은 없음)
    pairs = 0
    for r in range(n):
        visited_row = [False] * n
        left = (1 << m) - 1             # 모든 열을 아직 안 봤어요
        if match(r):
            pairs += 1
        if pairs > k:
            return False
    return True

# 이분 탐색으로 가장 작은 답 찾기
low, high = 1, 500000
while low < high:
    mid = (low + high) // 2
    if possible(mid):
        high = mid
    else:
        low = mid + 1
possible(low)                           # 정답으로 짝을 다시 짓기

# 짝이 없는 행에서 출발해 갈 수 있는 곳을 표시하기
visited_row = [False] * n
left = (1 << m) - 1
for r in range(n):
    if r not in row_of and not visited_row[r]:
        match(r)

# 가릴 줄: 표시 안 된 행 + 표시된 열
pick_row = [r + 1 for r in range(n) if not visited_row[r]]
pick_col = [c + 1 for c in range(m) if not left >> c & 1]

# 꼭 k개를 골라야 하니까 모자라면 아무 행이나 더 고르기
for r in range(1, n + 1):
    if len(pick_row) + len(pick_col) < k and r not in pick_row:
        pick_row.append(r)
pick_row.sort()

print(low)
print(len(pick_row), *pick_row)
print(len(pick_col), *pick_col)
#! big[r] :: r행에서 큰 칸이 있는 열들이에요. 열마다 전구가 하나씩 있다고 생각하고, 켜진 전구를 <b>수 하나</b>에 모아 담았어요.
#! left :: 아직 안 본 열들이에요. 역시 전구를 모은 수예요.
#! big[r] & left :: 둘 다 켜진 전구만 남겨요. 300칸을 한 번에 볼 수 있어서 빨라요.
#! match(r) :: r행의 짝을 찾으면 True예요.
