import sys
num = list(map(int, sys.stdin.buffer.read().split()))

n = num[0]
count = num[1:n] + [1]          # 마지막 정점 다음은 줄이 하나예요

after = [0] * (n + 1)           # 다음에 갈 정점
st = [[1, 1]]                   # 이어진 길마다 [처음, 끝]. 맨 아래 줄은 1로 시작해요
before = count[0]

for v in range(2, n + 1):
    c = count[v - 1]
    if c > before:
        st.append([v, v])               # 새 줄 만들기
    elif c == before:
        after[st[-1][1]] = v            # 맨 위 줄 끝에 붙이기
        st[-1][1] = v
    else:
        head, tail = st.pop()           # 두 줄을 v로 잇기
        after[st[-1][1]] = v
        after[v] = head
        st[-1][1] = tail
    before = c

path = []
v = 1
while v != 0:
    path.append(v)
    v = after[v]
print(*path)
#! after[v] :: v번 다음에 갈 정점이에요.
#! st :: 이어진 길들을 쌓아 둔 스택이에요. <code>st[-1]</code>이 맨 위 줄이에요.
