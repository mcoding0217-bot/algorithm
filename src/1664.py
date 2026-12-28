import sys
from operator import mul
num = map(int, sys.stdin.buffer.read().split())

MOD = 42043
n = next(num)       # 돌리는 횟수
k = next(num)       # 조약돌 수
t = next(num)       # 숫자 개수

# 두 표를 합치기: 합이 i인 경우와 합이 j인 경우를 이으면 합은 i + j
def join(a, b):
    r = b[::-1]     # b를 뒤집어 두면 짝끼리 나란히 놓여요
    c = []
    for s in range(k + 1):      # 합이 s가 되는 짝을 모두 곱해서 더하기
        c.append(sum(map(mul, a[:s + 1], r[k - s:])) % MOD)
    return c

power = [0] * (k + 1)           # 처음에는 1번 돌린 표
for i in range(t):
    x = next(num)
    if x <= k:
        power[x] += 1

result = [0] * (k + 1)          # 처음에는 0번 돌린 표
result[0] = 1                   # 안 돌리면 합이 0인 경우 1가지

while n > 0:
    if n % 2 == 1:
        result = join(result, power)    # 홀수면 답에 합치기
    n //= 2
    if n > 0:
        power = join(power, power)      # 1번, 2번, 4번, 8번...

print(sum(result) % MOD)        # 합이 k 이하인 경우 모두 더하기
#! power :: 1번, 2번, 4번, 8번… 돌린 표예요.
#! result :: 답이 될 표예요.
#! map(mul, …) :: 나란히 놓인 두 수를 하나씩 곱해요. for를 두 번 쓰는 것보다 훨씬 빨라요.
