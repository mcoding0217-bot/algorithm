#include <cstdio>
#include <cstdlib>
using namespace std;

int s[3005];

int main() {
    int n, k1, k2;
    scanf("%d %d %d", &n, &k1, &k2);
    for (int i = 1; i <= n; i++) scanf("%d", &s[i]);

    for (int i = 1; i <= n; i++) {
        int count = 0;                       // i번 학생의 이웃 수
        for (int j = 1; j <= n; j++) {
            if (i == j) continue;            // 나는 내 이웃이 아니에요
            int dist = abs(i - j);
            if (s[i] == s[j] && dist <= k1) count++;
            if (s[i] != s[j] && dist <= k2) count++;
        }
        printf("%d ", count);
    }
    printf("\n");
    return 0;
}
