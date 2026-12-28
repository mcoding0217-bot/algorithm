n, s = map(int, input().split())
a = list(map(int, input().split()))

half = n // 2
total = sum(a[half:]) - sum(a[:half])   # 큰 절반은 더하고, 작은 절반은 빼기

if n % 2 == 0:
    print(2 * total + s)        # 짝수 번 뒤집으면 +s
else:
    print(2 * total - s)        # 홀수 번 뒤집으면 -s
#! a[:half], a[half:] :: 앞쪽 작은 절반과 뒤쪽 큰 절반이에요. 입력이 작은 수부터 나와서 바로 나눌 수 있어요.
#! total :: 큰 절반의 합에서 작은 절반의 합을 뺀 수예요.
