n = int(input())
a = list(map(int, input().split()))

first = {}                      # first[x] = 카드 x를 처음 본 자리
answer = 0
for i in range(2 * n):
    x = a[i]
    if x not in first:
        first[x] = i                    # 처음 본 카드: 자리를 적어요
    else:
        between = i - first[x] - 1      # 두 번째 카드: 사이의 수를 세요
        answer = max(answer, between)

print(answer)
#! first :: 카드를 처음 본 자리를 적은 딕셔너리예요.
#! between :: 같은 카드 두 장 사이에 있는 카드의 수예요.
