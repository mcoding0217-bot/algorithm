#include <cstdio>
using namespace std;

int main() {
    int n;
    long long s;
    scanf("%d %lld", &n, &s);

    long long total = 0;
    for (int i = 0; i < n; i++) {
        long long a;
        scanf("%lld", &a);
        // 입력이 작은 수부터 나와요
        if (i < n / 2) total -= a;     // 작은 절반은 빼기
        else total += a;               // 큰 절반은 더하기
    }

    long long answer = 2 * total;
    if (n % 2 == 0) answer += s;       // 짝수 번 뒤집으면 +s
    else answer -= s;                  // 홀수 번 뒤집으면 -s

    printf("%lld\n", answer);
    return 0;
}
