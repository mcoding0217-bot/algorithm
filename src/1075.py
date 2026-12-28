import sys
num = map(int, sys.stdin.read().split())

n = next(num)
w = [next(num) for i in range(n)]
s = sorted(w)                   # 정리가 끝난 모습
lightest = s[0]                 # 전체에서 가장 가벼운 짐

goal = {}                       # goal[무게]: 그 짐이 가야 할 칸
for i in range(n):
    goal[s[i]] = i

done = [False] * n
answer = 0
for i in range(n):
    if done[i]:
        continue

    # i번 칸에서 시작해 고리 하나를 따라가기
    ring = []                   # 고리에 있는 짐들
    p = i
    while not done[p]:
        done[p] = True
        ring.append(w[p])
        p = goal[w[p]]          # 이 짐이 가야 할 칸으로 이동
    size = len(ring)
    if size == 1:               # 이미 제자리
        continue

    small = min(ring)           # 고리에서 가장 가벼운 짐
    # 방법 1: 고리에서 가장 가벼운 짐으로 정리하기
    way1 = sum(ring) + (size - 2) * small
    # 방법 2: 전체에서 가장 가벼운 짐을 잠깐 빌려 오기
    way2 = sum(ring) + small + (size + 1) * lightest
    answer += min(way1, way2)

print(answer)
#! goal :: 짐마다 가야 할 칸을 적은 딕셔너리예요.
#! ring :: 고리 하나에 들어 있는 짐들이에요.
#! small, lightest :: 고리에서 가장 가벼운 짐과 전체에서 가장 가벼운 짐이에요.
