import sys
k, text = sys.stdin.read().split(None, 1)
lines = text.split("$")         # $에서 나누면 식이 하나씩 나와요

# 한 줄을 읽어 (왼쪽 추 - 오른쪽 추)로 정리하기
# [a, b, c]는 a * A + b * B + c 라는 뜻이에요
def read_line(line):
    for sign in "<>|":
        if sign in line:
            left, right = line.split(sign)
            break
    rule = [left.count(w) - right.count(w) for w in "AB1"]
    return rule, sign

def flip(rule):                 # 양쪽 접시 바꾸기
    return [-v for v in rule]

# 모든 식이 한꺼번에 0보다 크게 되는 A와 B가 있을까?
def possible(rules):
    # 1. B 없애기: B가 +인 식과 -인 식을 짝지어 더하기
    only_a = []
    for a, b, c in rules:
        if b == 0:
            only_a.append((a, c))
        if b <= 0:
            continue
        for a2, b2, c2 in rules:
            if b2 < 0:
                only_a.append((a * -b2 + a2 * b, c * -b2 + c2 * b))
    # 2. A 없애기: 남은 숫자가 0보다 크지 않으면 말이 안 돼요
    for a, c in only_a:
        if a == 0 and c <= 0:
            return False
        if a <= 0:
            continue
        for a2, c2 in only_a:
            if a2 < 0 and c * -a2 + c2 * a <= 0:
                return False
    return True

rules = [[1, 0, 0], [0, 1, 0]]  # 추의 무게는 0보다 커요
k = int(k)
for i in range(k):
    rule, sign = read_line(lines[i])
    rules.append(rule if sign == ">" else flip(rule))

for i in range(k, k + 5):
    rule, sign = read_line(lines[i])
    left_ok = possible(rules + [rule])          # 왼쪽이 무겁다고 해 보기
    right_ok = possible(rules + [flip(rule)])   # 오른쪽이 무겁다고 해 보기
    if left_ok and not right_ok:
        print(">")
    elif right_ok and not left_ok:
        print("<")
    else:
        print("?")
#! read_line(line) :: 식 하나를 A, B, 1그램의 개수 차이로 정리해요.
#! left.count("A") :: 왼쪽 접시에 A가 몇 개 있는지 세요.
#! possible(rules) :: 모든 식에 맞는 A와 B가 있으면 True예요.
