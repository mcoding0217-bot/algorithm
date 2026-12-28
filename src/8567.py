import sys
num = list(map(int, sys.stdin.buffer.read().split()))

xs = num[1::2]                                  # 점들의 x
ys = num[2::2]                                  # 점들의 y
plus = [x + y for x, y in zip(xs, ys)]          # x + y
minus = [x - y for x, y in zip(xs, ys)]         # x - y

# 뾰족한 곳이 위: 밑변은 가장 낮은 점의 높이에 있어요
up = (max(plus) - min(ys)) - (min(minus) + min(ys))
# 뾰족한 곳이 아래: 밑변은 가장 높은 점의 높이에 있어요
down = (max(minus) + max(ys)) - (min(plus) - max(ys))

print(min(up, down))
#! num[1::2] :: 1번부터 한 칸씩 건너뛰며 골라요. 그래서 x만 모여요.
#! plus, minus :: 점마다 x + y와 x - y를 구해 둔 리스트예요.
#! up, down :: 뾰족한 곳이 위일 때와 아래일 때의 밑변 길이예요.
