import sys
num = map(int, sys.stdin.read().split())

n = next(num)
k = next(num)
c = next(num)
a = sorted(next(num) for i in range(n))

total = [0]                     # total[i] = 가벼운 물건 i개의 무게 합
for x in a:
    total.append(total[-1] + x)

out = []
r = 0                           # 가방에 담은 물건 수
for x in range(1, c + 1):
    # 도둑이 가져갈 K개는 남겨 두고, 담을 수 있으면 더 담아요
    while r + 1 <= n - k and total[r + 1] <= x:
        r += 1
    # 도둑은 남은 것 중 가벼운 K개를 가져가요
    out.append(total[r + k] - total[r])
print("\n".join(map(str, out)))
#! total[i] :: 가벼운 물건 i개의 무게 합이에요.
#! r :: 지금 가방에 담은 물건 수예요. 가방이 커질수록 늘어나기만 해요.
