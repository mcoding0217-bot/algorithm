import sys
num = map(int, sys.stdin.read().split())

# 점 (px, py)가 선의 어느 쪽에 있을까? 양수: 왼쪽, 음수: 오른쪽, 0: 선 위
def side(s, px, py):
    x1, y1, x2, y2 = s
    return (x2 - x1) * (py - y1) - (y2 - y1) * (px - x1)

# 선분이 정사각형 안을 지나갈까?
def passes(s):
    x1, y1, x2, y2 = s
    # 선분 전체가 왼쪽, 오른쪽, 아래쪽, 위쪽 바깥에만 있으면 안 지나가요
    if max(x1, x2) <= -10 or min(x1, x2) >= 10:
        return False
    if max(y1, y2) <= -10 or min(y1, y2) >= 10:
        return False
    # 네 꼭짓점이 선의 양쪽으로 나뉘어야 지나가요
    c = [side(s, 10, 10), side(s, 10, -10), side(s, -10, -10), side(s, -10, 10)]
    return max(c) > 0 and min(c) < 0

# 두 선이 정사각형 안에서 만날까?
def meet_inside(p, q):
    dx, dy = p[2] - p[0], p[3] - p[1]
    ex, ey = q[2] - q[0], q[3] - q[1]
    d = dx * ey - dy * ex
    if d == 0:                  # 나란하면 만나지 않아요
        return False
    t = (q[0] - p[0]) * ey - (q[1] - p[1]) * ex

    # 만나는 점은 (x / d, y / d). 나누지 않고 비교해서 오차가 없어요
    x = p[0] * d + dx * t
    y = p[1] * d + dy * t
    if d < 0:
        d, x, y = -d, -x, -y
    return -10 * d < x < 10 * d and -10 * d < y < 10 * d

n = next(num)
good = []                       # 정사각형을 지나가는 선분만 모으기
answer = 1                      # 처음에는 영역이 1개
for i in range(n):
    s = [next(num) for j in range(4)]
    if not passes(s):
        continue
    answer += 1                 # 선분 하나에 1개
    for p in good:
        if meet_inside(p, s):   # 만나는 점 하나에 1개
            answer += 1
    good.append(s)

print(answer)
#! side(…) :: 점이 선의 왼쪽에 있는지 오른쪽에 있는지 알려 줘요.
#! passes(s) :: 선분이 정사각형 안을 지나가면 True예요.
#! meet_inside(p, q) :: 두 선이 정사각형 안에서 만나면 True예요.
