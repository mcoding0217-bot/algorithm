#include <cstdio>
#include <algorithm>
using namespace std;

int main() {
    int n;
    scanf("%d", &n);

    const long long BIG = 1000000000000LL;
    long long minY = BIG, maxY = -BIG;
    long long minSum = BIG, maxSum = -BIG;      // x + y
    long long minDiff = BIG, maxDiff = -BIG;    // x - y

    for (int i = 0; i < n; i++) {
        long long x, y;
        scanf("%lld %lld", &x, &y);
        minY = min(minY, y);
        maxY = max(maxY, y);
        minSum = min(minSum, x + y);
        maxSum = max(maxSum, x + y);
        minDiff = min(minDiff, x - y);
        maxDiff = max(maxDiff, x - y);
    }

    // 뾰족한 곳이 위: 밑변은 가장 낮은 점의 높이에 있어요
    long long up = (maxSum - minY) - (minDiff + minY);
    // 뾰족한 곳이 아래: 밑변은 가장 높은 점의 높이에 있어요
    long long down = (maxDiff + maxY) - (minSum - maxY);

    printf("%lld\n", min(up, down));
    return 0;
}
