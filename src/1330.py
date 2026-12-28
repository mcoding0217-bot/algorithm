import sys
num = map(int, sys.stdin.read().split())

a = next(num)
b = next(num)
d = b - a                       # 처음 점의 차이

g = abs(d)
while g > 0 and g % 2 == 0:     # 홀수가 될 때까지 반으로 나누기
    g //= 2

for i in range(5):
    p = next(num)
    q = next(num)
    e = q - p                   # 물어본 점의 차이
    if d == 0:
        ok = (e == 0)                   # 차이가 0이면 계속 0
    elif d > 0:
        ok = (e > 0 and e % g == 0)     # 양수이고 g의 배수
    else:
        ok = (e < 0 and e % g == 0)     # 음수이고 g의 배수
    print("Y" if ok else "N")
#! d, e :: 처음 점의 차이와 물어본 점의 차이예요.
#! g :: 차이를 홀수가 될 때까지 반으로 나눈 수예요.
