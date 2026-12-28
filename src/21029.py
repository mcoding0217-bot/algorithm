import sys
num = map(int, sys.stdin.read().split())

n = next(num)
m = next(num)
a = [next(num) for i in range(n)]
b = [next(num) for i in range(m)]
pos = [0] * (n + 1)             # pos[v] = 수열 A에서 v의 자리
for i in range(n):
    pos[a[i]] = i
in_b = set(b)                   # B에 남는 수들

# 검사 1. 큰 수가 앞에 있던 두 수는 순서를 바꿀 수 없어요
def check():
    for i in range(m):
        p = pos[b[i]]
        for j in range(i + 1, m):
            if b[i] < b[j] and p > pos[b[j]]:
                return False
    return True

# 검사 2. 사라질 수 v마다 v를 없애 줄 더 작은 수를 찾아요
def make_group():
    group = [[] for i in range(m)]      # group[q] = b[q] 바로 앞에서 사라질 수들
    for v in range(n, 0, -1):           # 큰 수부터 -> 묶음 안이 내림차순
        if v in in_b:
            continue
        p = m - 1                       # v가 넘을 수 없는 마지막 수의 자리
        while p >= 0 and not (b[p] > v and pos[b[p]] < pos[v]):
            p -= 1
        q = p + 1
        while q < m and b[q] > v:       # 그 뒤에서 처음 만나는 작은 수
            q += 1
        if q == m:
            return None
        group[q].append(v)
    return group

group = make_group() if check() else None
if group is None:
    print("NO")
else:
    # 중간 목표 C: 사라질 수를 자기를 없애 줄 수 앞에 끼워 넣어요
    c = []
    for q in range(m):
        c += group[q] + [b[q]]

    swap = ["1 " + str(i) for i in range(n + 1)]    # 교환 연산을 글자로 미리 써 둬요
    out = []
    # 1단계. 교환 연산으로 A를 C로 만들어요
    for i in range(n):
        j = a.index(c[i], i)            # c[i]가 지금 있는 자리
        out += swap[j:i:-1]             # j, j-1, ..., i+1번째 교환
        a.insert(i, a.pop(j))           # 앞으로 옮겨진 모습
    # 2단계. 합치기 연산으로 사라질 수를 없애요
    where = 1
    for v in c:
        if v in in_b:
            where += 1
        else:
            out.append("2 " + str(where))

    print("YES")
    print(len(out))
    print("\n".join(out))
#! pos[v] :: 처음 줄 A에서 v가 있는 자리예요.
#! group[q] :: B의 q번 수 바로 앞에서 사라질 수들이에요.
#! c :: 교환만으로 만들 중간 목표예요.
#! swap[j:i:-1] :: 한 수를 j번에서 i번까지 앞으로 옮기는 교환들이에요. 한꺼번에 붙여서 빨라요.
