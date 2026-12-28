n = int(input())
a = list(map(int, input().split()))

first = {}                      # 각 수가 처음 나온 자리
last = {}                       # 각 수가 마지막으로 나온 자리
for i in range(n):
    if a[i] not in first:
        first[a[i]] = i
    last[a[i]] = i

answer = 0
order = sorted(first)           # 나온 수들을 작은 것부터
for i in range(1, len(order)):
    before = order[i - 1]       # 바로 앞의 작은 수
    v = order[i]
    # 작은 수의 마지막이 큰 수의 처음보다 뒤면 섞여 있어요
    if last[before] > first[v]:
        answer += 1

print(answer)
#! first, last :: 각 수가 처음과 마지막으로 나온 자리를 적은 딕셔너리예요.
#! order :: 나온 수들을 작은 것부터 줄 세운 리스트예요.
