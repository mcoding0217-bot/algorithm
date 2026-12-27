#include <cstdio>
#include <algorithm>
using namespace std;

int cnt[7];   // cnt[x] = 윗면이 x인 주사위 개수

int main() {
    int n;
    scanf("%d", &n);
    for (int i = 0; i < n; i++) {
        int x;
        scanf("%d", &x);
        cnt[x]++;
    }

    int answer = 0;
    // 짝꿍은 (1,6), (2,5), (3,4)
    for (int x = 1; x <= 3; x++) {
        int p = cnt[x], q = cnt[7 - x];
        if (p + q == 0) continue;          // 이 짝꿍은 주사위가 없어요
        answer += max(1, abs(p - q));      // 개수 차이만큼, 적어도 1개
    }

    printf("%d\n", answer);
    return 0;
}
