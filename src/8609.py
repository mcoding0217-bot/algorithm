import sys
import gc
from bisect import bisect_left, bisect_right

gc.disable()        # 메모리 자동 정리를 끄면 더 빨라요

def main():
    num = list(map(int, sys.stdin.buffer.read().split()))
    n = num[0]
    x = num[1:2 * n + 1:2]
    power = num[2:2 * n + 1:2]
    q = num[2 * n + 1]

    # 점프대마다 다음 점프대와, 맨 오른쪽 점프대까지 가는 시간을 구해요
    # come[j]: 다음 점프대가 j인 점프대들
    time = [0] * n
    come = [[] for i in range(n)]
    for i in range(n - 2, -1, -1):
        p = power[i]
        need = x[i + 1] - x[i]
        t = 1
        if p < need:
            # 두 배씩 k번 커져야 다음 점프대에 닿아요. 그동안은 제자리로 돌아와요
            k = ((need - 1) // p).bit_length()
            t += k + p * ((1 << k) - 1)
            p <<= k
        land = x[i] + p
        j = bisect_right(x, land, i + 1) - 1
        come[j].append(i)
        time[i] = time[j] + t + land - x[j]

    # 질문마다 처음 만날 점프대를 찾아 모아 둬요
    out = [0] * q
    ask = [[] for i in range(n)]
    for k in range(q):
        s = num[2 * n + 2 + 2 * k]
        t = num[2 * n + 3 + 2 * k]
        i = bisect_right(x, s) - 1      # 왼쪽에서 처음 만날 점프대
        if i < 0 or t <= s - x[i]:
            out[k] = s - t              # 만나기 전에 시간이 끝나요
        else:
            ask[i].append((k, t - (s - x[i])))

    # 맨 오른쪽 점프대에서 거꾸로 따라가며, 지나온 길을 적어 둬요
    line = [0] * n                      # 지나온 점프대들의 time (작은 수부터)
    who = [0] * n                       # 지나온 점프대들의 번호
    st = [(n - 1, 0)]
    while st:
        i, depth = st.pop()
        line[depth] = time[i]
        who[depth] = i
        for k, t in ask[i]:
            # 남은 시간으로 갈 수 있는 가장 먼 점프대 (이분 탐색)
            goal = time[i] - t
            d = bisect_left(line, goal, 0, depth + 1)
            a = who[d]
            t = line[d] - goal

            # 이제 a번 점프대에서 남은 시간만큼 직접 움직여요
            # 다음 점프대에 닿기 전까지 m번 뛰었다가 돌아와요
            p = power[a]
            if t > 1 + p:
                m = (t // p + 1).bit_length()
                while m + p * ((1 << m) - 1) >= t:
                    m -= 1
                t -= m + p * ((1 << m) - 1)
                p <<= m
            out[k] = x[a] if t == 0 else x[a] + p - (t - 1)
        for j in come[i]:
            st.append((j, depth + 1))

    print("\n".join(map(str, out)))

main()
#! time[i] :: i번 점프대에서 맨 오른쪽 점프대까지 가는 시간이에요. 두 점프대의 time을 빼면 그 사이의 시간이 나와요.
#! bit_length() :: 두 배를 몇 번 해야 하는지 바로 알려 줘요. 하나씩 곱해 보지 않아도 돼요.
#! come[j] :: 다음 점프대가 j번인 점프대들이에요. 거꾸로 따라갈 때 써요.
#! line, who :: 맨 오른쪽 점프대에서 지금 점프대까지 지나온 길이에요.
#! C++는 1번, 2번, 4번…씩 옮겨 간 큰 표를 만들어요. 파이썬은 질문을 모아 두고, 지나온 길에서 <b>이분 탐색 한 번</b>으로 답을 찾아요.
#! gc.disable() :: 파이썬은 일하는 중간에 안 쓰는 메모리를 치워요. 짧은 프로그램이라 꺼 두어도 괜찮아요.
