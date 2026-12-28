import sys
def main():
    num = map(int, sys.stdin.buffer.read().split())

    n = next(num)
    s = []                          # 크기
    c = []                          # 용량
    for i in range(n):
        s.append(next(num))
        c.append(next(num))

    # 큰 수를 작은 등수로 바꿔요
    index = {}
    for x in sorted(set(s + c)):
        index[x] = len(index)

    base = 1
    while base < len(index) + 2:
        base *= 2
    top = [0] * (2 * base)          # 이 칸에서 가장 많이 겹친 수
    add = [0] * (2 * base)          # 이 칸 전체에 더한 수

    out = []
    for i in range(n):
        # 용량보다 크고 크기 이하인 곳에 1을 더해요
        # 구간 바로 바깥의 두 칸에서 위로 올라가며 고쳐요
        a = base + index[c[i]] + 1
        b = base + index[s[i]] + 2
        while a ^ b != 1:
            if a % 2 == 0:
                top[a + 1] += 1
                add[a + 1] += 1
            if b % 2 == 1:
                top[b - 1] += 1
                add[b - 1] += 1
            a //= 2
            b //= 2
            x = top[2 * a]
            y = top[2 * a + 1]
            top[a] = (x if x > y else y) + add[a]
            x = top[2 * b]
            y = top[2 * b + 1]
            top[b] = (x if x > y else y) + add[b]
        while a > 1:
            a //= 2
            x = top[2 * a]
            y = top[2 * a + 1]
            top[a] = (x if x > y else y) + add[a]
        out.append(top[1])          # 가장 많이 겹친 수가 답
    print("\n".join(map(str, out)))

main()
#! index :: 큰 수를 작은 등수로 바꿔 주는 딕셔너리예요.
#! top, add :: 가장 많이 겹친 수와, 그 칸 전체에 더한 수예요. <code>top[1]</code>이 답이에요.
#! C++는 재귀로 구간을 나눠요. 파이썬은 재귀가 느려서, 아래에서 위로 올라가며 고쳐요.
#! main() :: 모든 일을 함수 하나에 넣었어요. 파이썬은 함수 안에서 더 빨리 돌아요.
