import sys
import gc

gc.disable()        # 메모리 자동 정리를 끄면 더 빨라요

def main():
    num = list(map(int, sys.stdin.buffer.read().split()))
    n = num[0]
    q = num[1]
    d = num[2:n + 2]

    # 튼튼한 순서로 등수를 매겨요
    order = sorted(range(n), key=d.__getitem__, reverse=True)
    rank = [0] * n
    for i in range(n):
        rank[order[i]] = i + 1

    ask = [[] for i in range(n)]        # 위치마다 질문 번호들
    for j in range(q):
        ask[num[n + 2 + 2 * j] - 1].append(j)

    # 방어력의 합과 개수를 수 하나에 담아요: 합 * ONE + 개수
    ONE = 1 << 20
    size = 1
    while size <= n:
        size *= 2
    steps = []                          # 큰 걸음부터: ..., 4, 2, 1
    k = size // 2
    while k > 0:
        steps.append(k)
        k //= 2
    BIG = 1 << 100
    tree = [0] * (n + 1) + [BIG] * (size - n)       # 펜윅 트리. n보다 뒤는 못 가게 막아요

    answer = [-1] * q
    total = 0
    for x in range(n):
        # x번 더미를 자기 등수 자리에 넣어요
        total += d[x]
        v = d[x] * ONE + 1
        i = rank[x]
        while i <= n:
            tree[i] += v
            i += i & -i

        # 여기까지의 질문에 답해요
        for j in ask[x]:
            p = num[n + 3 + 2 * j]
            if total < p:
                continue
            # 합이 화살 힘보다 작은 동안 앞 등수부터 크게 건너뛰어요
            left = p * ONE              # 남은 화살 힘
            pos = 0
            for step in steps:
                v = tree[pos + step]
                if v < left:
                    pos += step
                    left -= v
            count = -left % ONE         # 건너뛴 더미의 개수
            answer[j] = count + 1       # 하나만 더 놓으면 막아요

    print("\n".join(map(str, answer)))

main()
#! rank[i] :: i번 더미가 몇 번째로 튼튼한지예요.
#! 합 * ONE + 개수 :: 두 수를 하나로 합친 거예요. 표를 한 번만 고치면 합과 개수가 함께 바뀌어요.
#! -left % ONE :: 합쳐 둔 수에서 개수만 꺼내요.
#! main() :: 모든 일을 함수 하나에 넣었어요. 파이썬은 함수 안에서 더 빨리 돌아요.
#! gc.disable() :: 파이썬은 일하는 중간에 안 쓰는 메모리를 치워요. 짧은 프로그램이라 꺼 두어도 괜찮아요.
