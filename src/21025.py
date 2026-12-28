n, k = map(int, input().split())
a = list(map(int, input().split()))

b = [0] * n
b[n - 1] = a[n - 1]             # 맨 뒤 학생은 갈 수 있는 가장 오른쪽에 서요

# 뒤에서 앞으로 오면서 자리를 정해요
for i in range(n - 2, -1, -1):
    b[i] = min(a[i], b[i + 1] - k)

print(*b)
#! a[i], b[i] :: 학생이 넘을 수 없는 선과 실제로 서는 자리예요.
#! print(*b) :: 리스트의 값을 빈칸을 두고 한 줄로 출력해요.
