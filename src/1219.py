import sys
num = map(int, sys.stdin.read().split())

rows = next(num)
cols = next(num)
paper = next(num)
n = next(num)

col = []                # 잘못 칠해진 칸의 열 번호
tallest = 1             # 가장 높은 곳의 행 번호
for i in range(n):
    tallest = max(tallest, next(num))
    col.append(next(num))
col.sort()

# 크기가 size일 때 필요한 색종이 수 세기
def count(size):
    used = 0
    covered = 0                     # 여기까지 가렸어요
    for c in col:
        if c > covered:             # 아직 안 가려진 칸
            used += 1               # 이 칸부터 새 색종이 붙이기
            covered = c + size - 1
    return used

# 밑변에 맞춰 붙이니까 색종이는 적어도 tallest만큼 커야 해요
low = tallest
high = max(rows, cols)
while low < high:
    size = (low + high) // 2
    if count(size) <= paper:
        high = size                 # 되면 더 작게
    else:
        low = size + 1              # 안 되면 더 크게

print(low)
#! count(size) :: 색종이 크기가 size일 때 몇 장이 필요한지 세요.
#! covered :: 지금까지 가린 마지막 열이에요.
#! low, high :: 답이 있을 수 있는 범위예요.
