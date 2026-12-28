import sys
def main():
    data = iter(sys.stdin.read().split())

    n = int(next(data))
    card = [next(data) for i in range(n)]
    m = int(next(data))
    k = int(next(data))

    # near[v]: v번 마을의 이웃들, same[색][v]: 그 색 길로 이어진 이웃들
    near = [[] for v in range(m + 1)]
    same = {}
    for color in "RGB":
        same[color] = [[] for v in range(m + 1)]
    for i in range(k):
        a = int(next(data))
        b = int(next(data))
        color = next(data)
        near[a].append(b)           # 길은 양쪽으로 다닐 수 있어요
        near[b].append(a)
        same[color][a].append(b)
        same[color][b].append(a)

    # now[v]: 지금 v번 마을에 있을 때의 최고 점수, -1은 올 수 없다는 뜻
    now = [-1] * (m + 1)
    now[1] = 0                      # 1번 마을에서 0점으로 시작
    answer = 0

    for c in card:                  # 카드를 한 장씩 내기
        after = [-1] * (m + 1)
        for v in range(1, m + 1):
            if near[v]:             # 이웃 중에서 점수가 가장 높은 곳
                after[v] = max([now[u] for u in near[v]])
            if same[c][v]:          # 카드와 색이 같은 길로 오면 10점 더
                best = max([now[u] for u in same[c][v]])
                if best >= 0:
                    after[v] = max(after[v], best + 10)
        now = after
        answer = max(answer, max(now))

    print(answer)

main()
#! now[v] :: 지금 v번 마을에 있을 때의 최고 점수예요. 못 오면 -1이에요.
#! after :: 카드를 한 장 더 낸 뒤의 표예요.
#! same[색][v] :: 그 색 길로 v번 마을과 이어진 이웃들이에요.
#! C++는 길을 하나씩 보지만, 여기서는 마을마다 이웃을 한꺼번에 봐요. 파이썬에서는 이쪽이 더 빨라요.
#! main() :: 모든 일을 함수 하나에 넣었어요. 파이썬은 함수 안에서 더 빨리 돌아요.
