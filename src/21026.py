n = int(input())
a = list(map(int, input().split()))

answer = 0
# 짝꿍은 (1, 6), (2, 5), (3, 4)
for x in range(1, 4):
    p = a.count(x)
    q = a.count(7 - x)
    if p + q == 0:                      # 이 짝꿍은 주사위가 없어요
        continue
    answer += max(1, abs(p - q))        # 개수 차이만큼, 적어도 1개

print(answer)
#! a.count(x) :: 윗면이 x인 주사위가 몇 개인지 세요.
#! p, q :: 짝꿍인 두 수의 주사위 개수예요.
