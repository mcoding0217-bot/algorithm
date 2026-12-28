import sys
num = map(int, sys.stdin.read().split())

# 바깥 테두리까지 한 줄씩 넉넉하게
black = [[False] * 102 for i in range(102)]
n = next(num)
for i in range(n):
    x = next(num)
    y = next(num)
    # 번호를 1칸 밀어서, 0번과 101번 줄은 언제나 흰 칸으로 남겨요
    for b in range(y + 1, y + 11):
        for a in range(x + 1, x + 11):
            black[b][a] = True

answer = 0
for y in range(1, 101):
    for x in range(1, 101):
        if not black[y][x]:
            continue
        # 검은 칸의 네 이웃 중 흰 칸이 있는 쪽이 둘레예요
        if not black[y + 1][x]:     # 위
            answer += 1
        if not black[y - 1][x]:     # 아래
            answer += 1
        if not black[y][x - 1]:     # 왼쪽
            answer += 1
        if not black[y][x + 1]:     # 오른쪽
            answer += 1

print(answer)
#! black :: 검은 칸이면 True예요.
#! 정올은 이 문제에서 메모리를 3MiB만 쓰게 해요. 파이썬은 켜지기만 해도 그보다 많이 써서, <b>제출은 C++로</b> 하는 것이 좋아요.
