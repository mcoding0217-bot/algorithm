#include <cstdio>
#include <string>
#include <algorithm>
using namespace std;

long long a[5005], sum[5005];    // sum[i] = 가벼운 물건 i개의 무게 합

int main() {
    int n, k, c;
    scanf("%d %d %d", &n, &k, &c);
    for (int i = 1; i <= n; i++) scanf("%lld", &a[i]);
    sort(a + 1, a + n + 1);
    for (int i = 1; i <= n; i++) sum[i] = sum[i - 1] + a[i];

    string out;
    int r = 0;                   // 가방에 담은 물건 수
    for (int x = 1; x <= c; x++) {
        // 도둑이 가져갈 K개는 남겨 두고, 담을 수 있으면 더 담아요
        while (r + 1 <= n - k && sum[r + 1] <= x) r++;
        // 도둑은 남은 것 중 가벼운 K개를 가져가요
        out += to_string(sum[r + k] - sum[r]);
        out += '\n';
    }
    fputs(out.c_str(), stdout);
    return 0;
}
