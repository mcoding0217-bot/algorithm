import sys

def main():
    num = list(map(int, sys.stdin.buffer.read().split()))
    n = num[0]

    # 큰 수를 작은 등수로 바꿔요
    xs = sorted(set(num[1:]))
    index = dict(zip(xs, range(len(xs))))
    base = 1
    while base < len(xs):
        base *= 2

    # gap[p] = 오른쪽 절반의 가장 많이 겹친 수 - 왼쪽 절반의 가장 많이 겹친 수
    gap = [0] * base
    best = 0                    # 전체에서 가장 많이 겹친 수
    out = []
    for i in range(1, 2 * n, 2):
        # 1. 용량 바로 뒤부터 끝까지 1을 더해요
        p = base + index[num[i + 1]]
        up = 1                  # 가장 많이 겹친 수가 바뀐 만큼
        while p > 1:
            if p % 2 == 0:      # 왼쪽이면 오른쪽 절반은 모두 1 늘어요
                p //= 2
                if up == 0:
                    if gap[p] >= 0:
                        up = 1
                    gap[p] += 1
            else:               # 오른쪽이면 왼쪽 절반은 그대로예요
                p //= 2
                if up == 1:
                    if gap[p] < 0:
                        up = 0
                    gap[p] += 1
        best += up

        # 2. 크기 바로 뒤부터 끝까지 1을 빼요
        p = base + index[num[i]]
        up = -1
        while p > 1:
            if p % 2 == 0:
                p //= 2
                if up == 0:
                    if gap[p] > 0:
                        up = -1
                    gap[p] -= 1
            else:
                p //= 2
                if up == -1:
                    if gap[p] <= 0:
                        up = 0
                    gap[p] -= 1
        best += up
        out.append(best)        # 가장 많이 겹친 수가 답
    print("\n".join(map(str, out)))

main()
#! index :: 큰 수를 작은 등수로 바꿔 주는 딕셔너리예요.
#! gap[p] :: 오른쪽 절반과 왼쪽 절반의 차이예요. 차이만 적으면 고칠 곳이 적어요.
#! up :: 아래쪽에서 가장 많이 겹친 수가 바뀐 만큼이에요. 위로 올라가며 전해 줘요.
#! C++는 구간을 여러 칸으로 나눠서 더해요. 파이썬은 <b>"여기부터 끝까지 1 더하기"와 "여기부터 끝까지 1 빼기"</b>, 두 번으로 바꿔서 더 빨라요.
