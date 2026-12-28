import sys
from bisect import bisect_right
def main():
    num = map(int, sys.stdin.buffer.read().split())

    n = next(num)
    x = []
    power = []
    for i in range(n):
        x.append(next(num))
        power.append(next(num))

    # 점프대마다 다음 점프대와, 맨 오른쪽 점프대까지 가는 시간을 구해요
    to = [n - 1] * n
    time = [0] * n
    for i in range(n - 2, -1, -1):
        p = power[i]
        t = 0
        while x[i] + p < x[i + 1]:
            t += 1 + p                      # 뛰었다가 제자리로 돌아와요
            p *= 2
        land = x[i] + p
        j = bisect_right(x, land) - 1
        to[i] = j
        time[i] = time[j] + t + 1 + (land - x[j])

    # 점프대를 1, 2, 4, 8...번 옮겨 간 곳
    jump = [to]
    for k in range(1, n.bit_length()):
        jump.append([jump[-1][j] for j in jump[-1]])
    jump.reverse()                          # 큰 점프부터

    out = []
    q = next(num)
    for i in range(q):
        s = next(num)
        t = next(num)
        i = bisect_right(x, s) - 1          # 왼쪽에서 처음 만날 점프대
        if i < 0 or t <= s - x[i]:
            out.append(s - t)               # 만나기 전에 시간이 끝나요
            continue
        t -= s - x[i]

        goal = time[i] - t                  # 남은 시간이 이보다 작아지면 안 돼요
        for table in jump:
            if time[table[i]] >= goal:
                i = table[i]
        t = time[i] - goal

        # 이제 i번 점프대에서 남은 시간만큼 직접 움직여요
        p = power[i]
        while t > 1 + p:
            t -= 1 + p
            p *= 2
        if t == 0:
            out.append(x[i])
        else:
            out.append(x[i] + p - (t - 1))
    print("\n".join(map(str, out)))

main()
#! to[i] :: i번 점프대 다음에 만나는 점프대예요.
#! time[i] :: i번 점프대에서 맨 오른쪽 점프대까지 가는 시간이에요. 두 점프대의 time을 빼면 그 사이의 시간이 나와요.
#! jump :: 점프대를 1번, 2번, 4번… 옮겨 간 곳을 적은 표예요.
#! main() :: 모든 일을 함수 하나에 넣었어요. 파이썬은 함수 안에서 더 빨리 돌아요.
