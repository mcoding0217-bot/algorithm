import sys
num = map(int, sys.stdin.read().split())

# x와 y에서 하나씩 꺼내 z에 두 개 담기
def work(s, x, y, z):
    s[x] -= 1
    s[y] -= 1
    s[z] += 2

# t번 바구니에 모두 모으기. 지나온 상태들을 돌려주고, 막히면 None
def collect(s, t):
    s = s[:]                    # 원래 바구니는 그대로 두고 복사해서 써요
    path = []
    while True:
        # 나머지 세 바구니를 계란이 많은 순서 a, b, c로 정하기
        others = [i for i in range(4) if i != t]
        a, b, c = sorted(others, key=lambda i: -s[i])
        rest = s[a] + s[b] + s[c]       # 아직 못 모은 계란
        if rest == 0:
            return path

        if rest % 2 == 1 and s[t] > 0:  # 홀수면 짝수로 만들기
            work(s, t, a, c)
        elif s[a] > s[b] + s[c]:        # a가 너무 많으면 나누기
            if s[b] > 0:
                work(s, a, b, c)
            elif s[t] > 0:
                work(s, t, a, b)
            else:
                return None
        elif s[b] > 0:                  # 두 개씩 모으기
            work(s, a, b, t)
        else:
            return None
        path.append(s[:])

k = next(num)
start = [next(num) for i in range(4)]

# 첫 작업을 안 하기도 하고, 할 수 있는 첫 작업을 모두 해 보기도 해요
first = [[start]]
for x in range(4):
    for y in range(x + 1, 4):
        for z in range(4):
            if z != x and z != y and start[x] > 0 and start[y] > 0:
                s = start[:]
                work(s, x, y, z)
                first.append([start, s])

best = None
for f in first:
    for t in range(4):                  # 모을 바구니도 모두 해 보기
        path = collect(f[-1], t)
        if path is None:
            continue
        if best is None or len(f + path) < len(best):
            best = f + path

for s in best:
    print(*s)
#! work(…) :: 계란을 옮기는 작업 한 번이에요.
#! collect(s, t) :: t번 바구니에 모으면서 지나온 상태들을 돌려줘요.
#! s[:] :: 리스트를 복사해요. 복사하지 않으면 원래 리스트까지 바뀌어요.
