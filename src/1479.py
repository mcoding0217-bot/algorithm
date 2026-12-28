import sys
from bisect import bisect_left
num = map(int, sys.stdin.buffer.read().split())

MOD = 20070713
n = next(num)
robot = []                      # (오른쪽 끝, 왼쪽 끝)
for i in range(n):
    left = next(num)
    right = next(num)
    robot.append((right, left))
robot.sort()                    # 오른쪽 끝이 빠른 순서로
ends = [r[0] for r in robot]

# dp[i]: 앞의 로봇 i개 중에서, 서로 겹치지 않게 장치를 안 붙일 로봇을 고르는 방법 수
dp = [1]                        # 아무도 안 고르는 방법 1가지
for right, left in robot:
    # 오른쪽 끝이 left보다 앞에 있는 로봇의 수 (이분 탐색)
    p = bisect_left(ends, left)
    dp.append((dp[-1] + dp[p]) % MOD)       # 안 고르기 + 고르기

print(dp[n])
#! ends :: 오른쪽 끝만 모은 리스트예요. 이분 탐색에 써요.
#! dp[p] :: 이 로봇을 고를 때, 겹치지 않는 앞쪽 로봇들의 방법 수예요.
