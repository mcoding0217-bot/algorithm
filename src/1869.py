import sys
data = iter(sys.stdin.read().split())

n = int(next(data))
card = [next(data) for i in range(n)]
m = int(next(data))
k = int(next(data))

# near[v]: v번 마을의 이웃들, same[색][v]: 그 색 길로 이어진 이웃들 (모두 집합)
near = [set() for v in range(m + 1)]
same = {}
for color in "RGB":
    same[color] = [set() for v in range(m + 1)]
for i in range(k):
    a = int(next(data))
    b = int(next(data))
    color = next(data)
    near[a].add(b)              # 길은 양쪽으로 다닐 수 있어요
    near[b].add(a)
    same[color][a].add(b)
    same[color][b].add(a)

# 점수가 높은 마을부터 이웃에게 점수를 나눠 줘요. 먼저 받은 점수가 가장 높아요
def spread(road, point, after):
    left = {v for v in range(1, m + 1) if road[v]}      # 아직 못 받은 마을들
    for u in order:
        new = road[u] & left
        if new:
            left -= new
            score = now[u] + point
            for v in new:
                if score > after[v]:
                    after[v] = score
            if not left:                    # 모두 받았으면 끝
                break

# now[v]: 지금 v번 마을에 있을 때의 최고 점수, -1은 올 수 없다는 뜻
now = [-1] * (m + 1)
now[1] = 0                      # 1번 마을에서 0점으로 시작
answer = 0

for c in card:                  # 카드를 한 장씩 내기
    order = [v for v in range(1, m + 1) if now[v] >= 0]
    order.sort(key=now.__getitem__, reverse=True)       # 점수가 높은 마을부터
    after = [-1] * (m + 1)
    spread(near, 0, after)
    spread(same[c], 10, after)  # 카드와 색이 같은 길로 가면 10점 더
    now = after
    answer = max(answer, max(now))

print(answer)
#! now[v] :: 지금 v번 마을에 있을 때의 최고 점수예요. 못 오면 -1이에요.
#! order :: 점수가 높은 마을부터 줄 세운 리스트예요.
#! road[u] & left :: u번 마을의 이웃 중에서 아직 점수를 못 받은 마을들이에요.
#! C++는 모든 길을 하나씩 봐요. 파이썬은 점수가 높은 마을부터 나눠 줘서, 이미 받은 마을은 다시 보지 않아요. 그래서 훨씬 빨라요.
