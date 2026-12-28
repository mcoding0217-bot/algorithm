n, k1, k2 = map(int, input().split())
s = list(map(int, input().split()))

answer = []
for i in range(n):
    # 거리 k1 안에 있는 같은 학교 학생 (나는 빼요)
    near = s[max(0, i - k1):i + k1 + 1]
    same = near.count(s[i]) - 1

    # 거리 k2 안에 있는 다른 학교 학생
    far = s[max(0, i - k2):i + k2 + 1]
    other = len(far) - far.count(s[i])

    answer.append(same + other)

print(*answer)
#! s[처음:끝] :: 내 둘레의 학생만 잘라 내요. 왼쪽 끝이 0보다 작아지지 않게 <code>max</code>를 써요.
#! count :: 그 안에 같은 학교 학생이 몇 명인지 세요.
#! C++는 모든 학생을 하나씩 보지만, 파이썬은 잘라서 한 번에 세는 쪽이 빨라요.
