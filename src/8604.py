n = int(input())
a = list(map(int, input().split()))

now = 0                         # 지금 서 있는 곳
answer = 0                      # 이동 횟수
for x in a:
    gap = (x - 1) - now         # 점프할 곳까지의 거리
    if gap < 0:                 # 장애물이 바로 붙어 있어요
        answer = -1
        break
    answer += (gap + 1) // 2    # 2칸씩 가고, 1칸 남으면 걸어요
    answer += 1                 # 장애물 뛰어넘기
    now = x + 1

print(answer)
#! now :: 지금 서 있는 곳이에요.
#! gap :: 장애물 바로 앞까지의 거리예요.
#! (gap + 1) // 2 :: 2칸씩 갈 때의 횟수예요. <code>//</code>는 몫만 구해요.
