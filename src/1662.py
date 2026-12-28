import sys
num = map(int, sys.stdin.read().split())

n = next(num)
board = [[next(num) for c in range(n)] for r in range(n)]

# spots[line]: line번 ↘ 대각선에서 놓을 수 있는 칸들.
# 칸마다 ↙ 대각선 번호(행 + 열)만 적어요
spots = [[] for i in range(2 * n - 1)]
for r in range(n):
    for c in range(n):
        if board[r][c] == 1:
            spots[c - r + n - 1].append(r + c)
used = [False] * (2 * n)        # ↙ 대각선에 비숍이 이미 있으면 True

# lines[i]번 대각선에 비숍을 놓아 보기. count는 지금까지 놓은 수
def solve(i, count):
    global best
    # 남은 대각선마다 하나씩 다 놓아도 1등을 못 이기면 그만 (가지치기)
    if count + len(lines) - i <= best:
        return
    if i == len(lines):         # 마지막 대각선까지 다 봤어요
        best = count
        return
    for d in spots[lines[i]]:
        if not used[d]:
            used[d] = True              # 놓기
            solve(i + 1, count + 1)
            used[d] = False             # 되돌리기
    solve(i + 1, count)                 # 이 대각선에는 안 놓기

answer = 0
for color in range(2):          # 검은 칸과 흰 칸을 따로 풀기
    best = 0
    # 놓을 칸이 있는 대각선만, 칸이 적은 것부터
    lines = [i for i in range(color, 2 * n - 1, 2) if spots[i]]
    lines.sort(key=lambda i: len(spots[i]))
    solve(0, 0)
    answer += best

print(answer)
#! spots :: ↘ 대각선마다 놓을 수 있는 칸들이에요.
#! used :: 비숍이 이미 있는 ↙ 대각선이면 True예요.
#! lines :: 살펴볼 ↘ 대각선들이에요. 칸이 적은 것부터 보면 더 빨리 끝나요.
#! best :: 지금까지 가장 많이 놓은 수예요.
