import sys
num = map(int, sys.stdin.read().split())

black = [[0] * 100 for i in range(100)]     # 검은 칸이면 1
n = next(num)
for i in range(n):
    x = next(num)
    y = next(num)
    # 색종이 한 장은 가로 10칸, 세로 10칸
    for b in range(y, y + 10):
        for a in range(x, x + 10):
            black[b][a] = 1

best = 0
height = [0] * 100      # 이 칸부터 아래로 이어진 검은 칸 수
for y in range(100):
    # 1. 높이 구하기: 검은 칸이면 바로 아래 칸의 높이 + 1
    for x in range(100):
        if black[y][x] == 1:
            height[x] += 1
        else:
            height[x] = 0

    # 2. 왼쪽 끝을 정하고 오른쪽으로 한 칸씩 넓히기
    for left in range(100):
        low = 100       # 지금까지 가장 낮은 높이
        for right in range(left, 100):
            if height[right] < low:
                low = height[right]
            if low == 0:            # 흰 칸을 만나면 멈추기
                break
            area = low * (right - left + 1)
            if area > best:
                best = area

print(best)
#! black :: 도화지예요. 검은 칸이면 1이에요.
#! height :: 이 칸부터 아래로 이어진 검은 칸 수예요. 한 줄만 두고 고쳐 써요.
#! low :: 직사각형 안에서 가장 낮은 높이예요.
