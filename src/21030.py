import sys
def main():
    num = map(int, sys.stdin.buffer.read().split())

    n = next(num)
    q = next(num)
    a = [0] + [next(num) for i in range(n)]

    # 스택으로 양쪽의 더 큰 수와 사라지는 때를 구해요
    # 없으면 왼쪽은 0, 오른쪽은 n+1
    f = [0] * (n + 2)               # f[i] = i번 수가 사라지는 때 (몇 번째 변화)
    left = [0] * (n + 2)
    right = [n + 1] * (n + 2)
    st = []
    for i in range(1, n + 2):
        t = 0                       # i 왼쪽의 작은 수가 모두 사라지는 때
        while st and (i == n + 1 or a[st[-1]] < a[i]):
            k = st.pop()
            f[k] = max(f[k], t + 1)         # 오른쪽 작은 수들 다음에 사라져요
            t = f[k]
            right[k] = i
        if i <= n:
            f[i] = t + 1                    # 왼쪽 작은 수들 다음에 사라져요
            left[i] = st[-1] if st else 0
            st.append(i)

    # 더 큰 수로 1, 2, 4, 8...번 점프한 곳
    R = [right]
    L = [left]
    for k in range(1, n.bit_length()):
        R.append([R[-1][j] for j in R[-1]])
        L.append([L[-1][j] for j in L[-1]])
    steps = [(1 << k, R[k], L[k]) for k in range(len(R) - 1, -1, -1)]

    bucket = [[] for t in range(n + 1)]     # bucket[t] = t번째에 사라지는 수들
    for i in range(1, n + 1):
        bucket[f[i]].append(i)
    ask = [[] for t in range(n + 1)]        # ask[t] = t번째 변화 뒤를 묻는 질문들
    for i in range(q):
        lo = next(num)
        hi = next(num)
        ask[next(num)].append((i, lo, hi))

    tree = [0] * (n + 1)                    # 개수를 빨리 세는 표 (펜윅 트리)
    def count(i):
        s = 0
        while i > 0:
            s += tree[i]
            i -= i & -i
        return s

    f[0] = f[n + 1] = n + 5                 # 울타리는 사라지지 않아요
    ans = [0] * q
    for t in range(1, n + 1):
        for i in bucket[t]:                 # t번째에 사라지는 수를 표시
            while i <= n:
                tree[i] += 1
                i += i & -i
        for id, lo, hi in ask[t]:
            gone = count(hi) - count(lo - 1)

            # 구간 안에서는 살아남는 수를 다시 빼요
            # (1) lo에서 오른쪽으로 점점 커지는 수들
            x = lo
            if f[x] <= t:
                gone -= 1
                for size, jump, other in steps:
                    y = jump[x]
                    if y <= hi and f[y] <= t:
                        x = y
                        gone -= size
            # (2) hi에서 왼쪽으로 점점 커지는 수들
            z = hi
            if f[z] <= t:
                gone -= 1
                for size, other, jump in steps:
                    y = jump[z]
                    if y >= lo and f[y] <= t:
                        z = y
                        gone -= size
            # 가장 큰 수를 두 번 뺐으면 한 번 돌려줘요
            if x == z and f[x] <= t:
                gone += 1

            ans[id] = (hi - lo + 1) - gone

    print("\n".join(map(str, ans)))

main()
#! f[i] :: i번 수가 몇 번째 변화에서 사라지는지예요.
#! R, L :: 오른쪽, 왼쪽의 더 큰 수로 1번, 2번, 4번… 점프한 곳이에요.
#! count(i) :: 앞에서 i번째까지 사라진 수의 개수예요.
#! main() :: 모든 일을 함수 하나에 넣었어요. 파이썬은 함수 안에서 더 빨리 돌아요.
