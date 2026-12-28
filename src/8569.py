import sys
def main():
    num = map(int, sys.stdin.buffer.read().split())

    n = next(num)
    q = next(num)
    d = [next(num) for i in range(n)]

    # 튼튼한 순서로 등수를 매겨요
    order = sorted(range(n), key=lambda i: -d[i])
    rank = [0] * n
    for i in range(n):
        rank[order[i]] = i + 1

    ask = [[] for i in range(n)]            # 위치마다 (질문 번호, 화살 힘)
    for j in range(q):
        x = next(num)
        ask[x - 1].append((j, next(num)))

    steps = [1 << k for k in range(n.bit_length() - 1, -1, -1)]     # ..., 4, 2, 1
    sum_tree = [0] * (n + 1)                # 방어력 합을 빨리 구하는 표 (펜윅 트리)
    cnt_tree = [0] * (n + 1)                # 개수를 빨리 구하는 표
    answer = [0] * q
    total = 0
    for x in range(n):
        # x번 더미를 자기 등수 자리에 넣어요
        total += d[x]
        i = rank[x]
        while i <= n:
            sum_tree[i] += d[x]
            cnt_tree[i] += 1
            i += i & -i

        # 여기까지의 질문에 답해요
        for j, p in ask[x]:
            if total < p:
                answer[j] = -1
                continue
            # 합이 화살 힘보다 작은 동안 앞 등수부터 크게 건너뛰어요
            pos = 0
            count = 0
            for step in steps:
                if pos + step <= n and sum_tree[pos + step] < p:
                    pos += step
                    p -= sum_tree[pos]      # 남은 화살 힘
                    count += cnt_tree[pos]
            answer[j] = count + 1           # 하나만 더 놓으면 막아요

    print("\n".join(map(str, answer)))

main()
#! rank[i] :: i번 더미가 몇 번째로 튼튼한지예요.
#! sum_tree, cnt_tree :: 방어력의 합과 더미의 개수를 빨리 구하는 표예요.
#! p :: 건너뛸 때마다 막은 만큼 줄어드는 화살의 힘이에요.
#! main() :: 모든 일을 함수 하나에 넣었어요. 파이썬은 함수 안에서 더 빨리 돌아요.
