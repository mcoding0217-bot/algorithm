import sys
sys.setrecursionlimit(30000)    # 재귀를 깊이 들어갈 수 있게
num = map(int, sys.stdin.read().split())

n = next(num)
m = next(num)
wall = [[False] * (n + 2) for i in range(n + 2)]
for i in range(m):
    r = next(num)
    c = next(num)
    wall[r][c] = True

down = [[0] * (n + 2) for i in range(n + 2)]    # 칸이 속한 ↘ 길의 번호
up = [[0] * (n + 2) for i in range(n + 2)]      # 칸이 속한 ↙ 길의 번호
go = [[]]                       # go[a]: ↘ 길 a와 만나는 ↙ 길들
up_count = 0
for r in range(1, n + 1):
    for c in range(1, n + 1):
        if wall[r][c]:
            continue
        # 바로 앞 대각선 칸에서 이어지면 같은 번호, 끊기면 새 번호
        if down[r - 1][c - 1]:
            down[r][c] = down[r - 1][c - 1]
        else:
            down[r][c] = len(go)
            go.append([])
        if up[r - 1][c + 1]:
            up[r][c] = up[r - 1][c + 1]
        else:
            up_count += 1
            up[r][c] = up_count
        go[down[r][c]].append(up[r][c])     # 칸 하나가 두 길을 이어 줘요

owner = [0] * (up_count + 1)    # owner[b]: ↙ 길 b와 짝이 된 ↘ 길
visited = [0] * (up_count + 1)

# ↘ 길 a의 짝을 찾기 (이분 매칭)
def match(a, turn):
    for b in go[a]:
        if visited[b] == turn:
            continue
        visited[b] = turn
        # 짝이 없거나, 지금 짝이 다른 길로 옮겨 갈 수 있으면 성공
        if owner[b] == 0 or match(owner[b], turn):
            owner[b] = a
            return True
    return False

answer = 0
for a in range(1, len(go)):
    # 실패한 길은 다음에도 실패해요. 그래서 성공했을 때만 표시를 새로 해요
    if match(a, answer + 1):
        answer += 1

print(answer)
#! down, up :: 칸마다 ↘ 길과 ↙ 길의 번호를 적은 표예요.
#! match(a, turn) :: a번 길의 짝을 찾으면 True예요.
#! sys.setrecursionlimit :: 파이썬은 재귀를 1,000번쯤에서 막아요. 더 깊이 들어가도 된다고 알려 줘요.
