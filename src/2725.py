import sys
num = map(int, sys.stdin.read().split())

n = next(num)       # 한 바퀴 칸 수
m = next(num)       # 목표 개수
now = next(num)     # 지금 위치

best_size = n       # 지금까지 가장 작은 힘의 크기
answer = 0          # 그때의 답 (+ 또는 -)

for i in range(m):
    target = next(num)

    # 시계방향으로 갈 때와 반시계방향으로 갈 때의 칸 수
    go = (target - now) % n
    back = n - go

    # 둘 중 가까운 쪽 고르기 (같으면 시계방향)
    if go <= back:
        size = go
        move = go
    else:
        size = back
        move = -back

    # 더 작으면 바꾸기, 크기가 같으면 양수로 바꾸기
    if size < best_size or (size == best_size and move > 0):
        best_size = size
        answer = move

print(answer)
#! go :: 시계방향으로 갈 칸 수예요. 파이썬의 <code>%</code>는 언제나 0 이상이라 음수 걱정이 없어요.
#! back :: 반시계방향으로 갈 칸 수예요.
#! best_size :: 지금까지 가장 작은 힘의 크기예요.
