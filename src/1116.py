import sys
num = map(int, sys.stdin.read().split())

best = 0            # 지금까지 가장 큰 수
best_row = 0        # 그 수가 있는 행
best_col = 0        # 그 수가 있는 열

for row in range(1, 10):
    for col in range(1, 10):
        x = next(num)
        if x > best:            # 더 큰 수가 나오면 1등 바꾸기
            best = x
            best_row = row
            best_col = col

print(best)
print(best_row, best_col)
#! best :: 지금까지 가장 큰 수예요.
#! best_row, best_col :: 1등이 있는 행과 열이에요.
