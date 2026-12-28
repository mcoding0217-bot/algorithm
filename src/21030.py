import sys
from bisect import bisect_left

def main():
    num = list(map(int, sys.stdin.buffer.read().split()))
    n = num[0]
    q = num[1]
    a = [0] + num[2:n + 2]

    # 질문마다 구간의 처음 lo, 끝 hi, 변화 횟수 when
    lo = num[n + 2::3]
    hi = num[n + 3::3]
    when = num[n + 4::3]
    by_lo = [[] for i in range(n + 1)]
    by_hi = [[] for i in range(n + 1)]
    by_when = [[] for i in range(n + 1)]
    for j in range(q):
        by_lo[lo[j]].append(j)
        by_hi[hi[j]].append(j)
        by_when[when[j]].append(j)

    # 스택으로 수마다 사라지는 때를 구해요
    f = [0] * (n + 1)           # f[i] = i번 수가 사라지는 때 (몇 번째 변화)
    st = []
    for i in range(1, n + 1):
        t = 0                   # i 왼쪽의 작은 수가 모두 사라지는 때
        while st and a[st[-1]] < a[i]:
            k = st.pop()
            if f[k] <= t:
                f[k] = t + 1            # 오른쪽 작은 수들 다음에 사라져요
            t = f[k]
        f[i] = t + 1                    # 왼쪽 작은 수들 다음에 사라져요
        st.append(i)
    t = 0
    while st:                           # 끝까지 남은 수들
        k = st.pop()
        if f[k] <= t:
            f[k] = t + 1
        t = f[k]

    # 구간 안에서 센 것 중 살아남는 수를 다시 빼요 (save에 모아요)
    save = [0] * q
    # (1) lo에서 오른쪽으로 점점 커지는 수들. 스택에 모두 들어 있어요
    where = []                  # 스택의 번호 (이분 탐색을 하려고 음수로)
    gone = []                   # 스택의 사라지는 때 (음수로)
    last = [0] * q              # 뺀 수 중 가장 큰 수의 번호
    for i in range(n, 0, -1):
        while where and a[-where[-1]] < a[i]:
            where.pop()
            gone.pop()
        where.append(-i)
        gone.append(-f[i])
        for j in by_lo[i]:
            k = max(bisect_left(where, -hi[j]), bisect_left(gone, -when[j]))
            if k < len(where):
                save[j] = len(where) - k
                last[j] = -where[k]
    # (2) hi에서 왼쪽으로 점점 커지는 수들
    where = []
    gone = []
    for i in range(1, n + 1):
        while where and a[where[-1]] < a[i]:
            where.pop()
            gone.pop()
        where.append(i)
        gone.append(-f[i])
        for j in by_hi[i]:
            k = max(bisect_left(where, lo[j]), bisect_left(gone, -when[j]))
            if k < len(where):
                save[j] += len(where) - k
                if where[k] == last[j]:         # 가장 큰 수를 두 번 뺐어요
                    save[j] -= 1

    # 변화를 하나씩 일으키며 사라진 수를 세요
    bucket = [[] for t in range(n + 1)]         # bucket[t] = t번째에 사라지는 수들
    for i in range(1, n + 1):
        bucket[f[i]].append(i)
    tree = [0] * (n + 1)                        # 개수를 빨리 세는 표 (펜윅 트리)
    ans = [0] * q
    for t in range(1, n + 1):
        for i in bucket[t]:
            while i <= n:
                tree[i] += 1
                i += i & -i
        for j in by_when[t]:
            c = 0                               # 구간 안에서 사라진 수
            i = hi[j]
            while i > 0:
                c += tree[i]
                i &= i - 1
            i = lo[j] - 1
            while i > 0:
                c -= tree[i]
                i &= i - 1
            ans[j] = (hi[j] - lo[j] + 1) - c + save[j]
    print("\n".join(map(str, ans)))

main()
#! f[i] :: i번 수가 몇 번째 변화에서 사라지는지예요.
#! where, gone :: 점점 커지는 수들의 번호와 사라지는 때를 쌓은 스택이에요.
#! save[j] :: j번 질문에서 살아남아서 다시 빼야 하는 수의 개수예요.
#! C++는 1번, 2번, 4번…씩 점프하는 큰 표를 만들어요. 파이썬은 질문을 모아 두고, 스택에서 <b>이분 탐색</b>으로 한 번에 세요.
