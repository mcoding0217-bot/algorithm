import sys
data = sys.stdin.read().split()

n = int(data[0])
a = data[1]                     # 한국이의 일정
b = data[2]                     # 정올이의 일정
p1, p3, p5, pp = map(int, data[3:7])

# 하루에 살 수 있는 방법을 모두 모아요
# buy[(l, r)] = 한국이 표 l일, 정올이 표 r일을 사는 가장 적은 돈
buy = {}
single = [(0, 0), (1, p1), (3, p3), (5, p5)]    # 안 사기, 1일권, 3일권, 5일권
for x, cost1 in single:
    for y, cost2 in single:
        for k in range(2):                      # 4일 묶음권을 사기도 해요
            key = (max(x, k * 4), max(y, k * 4))
            cost = cost1 + cost2 + k * pp
            if key not in buy or cost < buy[key]:
                buy[key] = cost

# now[(i, j)] = 한국이 표가 i일, 정올이 표가 j일 남았을 때 가장 적은 돈
now = {(0, 0): 0}
for d in range(n):
    after = {}
    for (i, j), money in now.items():
        for (x, y), price in buy.items():
            l = i if i > x else x
            r = j if j > y else y
            if a[d] == "1" and l == 0:          # 표가 없어요
                continue
            if b[d] == "1" and r == 0:
                continue
            key = (l - 1 if l > 0 else 0, r - 1 if r > 0 else 0)
            cost = money + price
            if key not in after or cost < after[key]:
                after[key] = cost
    now = after

print(min(now.values()))
#! buy :: 하루에 표를 사는 방법마다 가장 싼 값을 적은 딕셔너리예요.
#! now[(i, j)] :: 두 사람의 표가 i일, j일 남았을 때 가장 적은 돈이에요.
#! after :: 하루가 지난 뒤의 표예요.
