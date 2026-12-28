import sys
num = map(int, sys.stdin.buffer.read().split())

n = next(num)
k1 = next(num)
k2 = next(num)
x = []                          # 집의 위치
s = []                          # 학교
for i in range(n):
    x.append(next(num))
    s.append(next(num))
answer = [0] * n

# who에 있는 학생끼리, 거리 k 이하인 사람 수를 sign배로 더해요
def count_near(who, k, sign):
    home = [x[i] for i in who]
    size = len(home)
    left = 0
    right = 0
    for i in range(size):
        me = home[i]
        while me - home[left] > k:
            left += 1
        while right < size and home[right] - me <= k:
            right += 1
        answer[who[i]] += sign * (right - left - 1)     # 나는 빼요

# 1. 학교를 따지지 않고 거리 K2 이하를 모두 세요
order = sorted(range(n), key=x.__getitem__)             # 집 순서로 줄 세우기
count_near(order, k2, 1)

# 2. 같은 학교끼리는 K2로 센 것을 빼고 K1으로 다시 세요
school = {}                     # 학교마다 다니는 학생들 (집 순서)
for i in order:
    if s[i] in school:
        school[s[i]].append(i)
    else:
        school[s[i]] = [i]
for who in school.values():
    if len(who) > 1:
        count_near(who, k2, -1)
        count_near(who, k1, 1)

print(*answer)
#! count_near(who, k, sign) :: who 안에서 거리 k 이하인 사람을 세요. sign이 -1이면 빼요.
#! left, right :: 가까운 학생들의 왼쪽 끝과 오른쪽 끝이에요. 앞으로만 움직여요.
#! school :: 학교마다 다니는 학생들을 모은 딕셔너리예요.
