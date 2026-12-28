import sys
num = map(int, sys.stdin.buffer.read().split())

W = next(num)
H = next(num)
n = next(num)
x = [0] * n
y = [0] * n
for i in range(n):
    x[i] = next(num)
    y[i] = next(num)

# 왼쪽 아래에서 시계 반대 방향으로 테두리를 따라 걸은 거리
def walk(i):
    if y[i] == 0:                       # 아래쪽
        return x[i]
    if x[i] == W:                       # 오른쪽
        return W + y[i]
    if y[i] == H:                       # 위쪽
        return W + H + (W - x[i])
    return 2 * W + H + (H - y[i])       # 왼쪽

around = 2 * (W + H)    # 모눈종이 둘레
size = []               # size[i]: i번 꼭짓점에서 다음 꼭짓점까지의 길이
border = []             # border[i]: 그 변이 테두리 위에 있으면 True
start = -1              # 테두리 위에 있는 변 하나
for i in range(n):
    j = i + 1 if i + 1 < n else 0
    size.append(abs(x[i] - x[j]) + abs(y[i] - y[j]))
    if (x[i] == x[j] and (x[i] == 0 or x[i] == W)) or \
       (y[i] == y[j] and (y[i] == 0 or y[i] == H)):
        border.append(True)
        start = j
    else:
        border.append(False)

if start == -1:         # 테두리에 닿지 않으면 구멍 뚫린 조각 하나
    print(1, around + sum(size))
else:
    count = 0
    best = 0
    length = 0          # 테두리를 떠난 뒤 걸은 거리
    leave = start       # 테두리를 떠난 꼭짓점
    for k in range(n):
        i = (start + k) % n
        if border[i]:
            if length > 0:      # 테두리로 돌아왔으니 조각 하나 완성
                side = (walk(i) - walk(leave)) % around
                count += 1
                best = max(best, length + side)
            length = 0
            leave = (i + 1) % n
        else:
            length += size[i]
    print(count, best)
#! border[i] :: i번 변이 모눈종이 테두리 위에 있으면 True예요.
#! walk(i) :: i번 꼭짓점까지 테두리를 따라 걸은 거리예요.
#! leave :: 테두리를 떠난 꼭짓점이에요.
