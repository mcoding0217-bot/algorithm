import sys
num = map(int, sys.stdin.buffer.read().split())

MOD = 1000000007
t = next(num)
for test in range(t):
    n = next(num)
    man = [False] * (2 * n + 1)
    for i in range(n):
        l = next(num)
        r = next(num)
        man[l] = True

    # st의 한 칸 = 아직 안 닫힌 커플. 표[a] = 바깥 커플이 a쌍일 때
    # 안쪽 커플들의 계산 결과를 모두 곱한 값
    st = [[1]]                          # 맨 바깥
    for i in range(1, 2 * n + 1):
        if man[i]:
            st.append([1] * (len(st) + 1))
            continue
        inner = st.pop()                # 이 커플의 안쪽
        outer = st[-1]
        for a in range(len(outer)):
            # 새 짝 찾기: a+1명 중에서 골라요
            # 옛 짝을 다시 만난 경우는 빼요
            f = (a + 1) * inner[a + 1] - inner[a]
            outer[a] = outer[a] * f % MOD
    print(st[0][0])
#! st :: 아직 안 닫힌 커플마다 표를 하나씩 쌓아 둔 스택이에요.
#! inner, outer :: 방금 닫힌 커플의 안쪽 표와 바깥쪽 표예요.
#! 파이썬의 <code>%</code>는 음수를 나눠도 0 이상이 나와서, MOD를 더해 줄 필요가 없어요.
