#include <cstdio>
#include <algorithm>
using namespace std;

typedef long long ll;
const int MAX = 300005;
const ll FAR = 1000000000000000000LL;   // 아주 긴 시간
int n;
ll x[MAX], p[MAX];
int to_[19][MAX];       // 점프대를 2의 거듭제곱 번 옮겨 간 곳
ll time_[19][MAX];      // 그때까지 걸리는 시간

// 입력이 아주 많아서 scanf보다 빠르게 읽어요
long long readNum() {
    int c = getchar();
    while (c != '-' && (c < '0' || c > '9')) c = getchar();
    bool minus = (c == '-');
    if (minus) c = getchar();
    long long v = 0;
    while (c >= '0' && c <= '9') {
        v = v * 10 + (c - '0');
        c = getchar();
    }
    return minus ? -v : v;
}

int main() {
    n = readNum();
    for (int i = 0; i < n; i++) {
        x[i] = readNum();
        p[i] = readNum();
    }

    // 점프대마다 다음 점프대와 걸리는 시간을 구해요
    to_[0][n - 1] = n - 1;
    time_[0][n - 1] = FAR;              // 맨 오른쪽 점프대는 못 떠나요
    for (int i = 0; i < n - 1; i++) {
        ll power = p[i], t = 0;
        while (x[i] + power < x[i + 1]) {
            t += 1 + power;             // 뛰었다가 제자리로 돌아와요
            power *= 2;
        }
        ll land = x[i] + power;
        int j = upper_bound(x, x + n, land) - x - 1;
        to_[0][i] = j;
        time_[0][i] = t + 1 + (land - x[j]);
    }
    for (int k = 1; k < 19; k++)
        for (int i = 0; i < n; i++) {
            int mid = to_[k - 1][i];
            to_[k][i] = to_[k - 1][mid];
            time_[k][i] = min(FAR, time_[k - 1][i] + time_[k - 1][mid]);
        }

    int q = readNum();
    while (q--) {
        ll s = readNum(), t = readNum();
        int i = upper_bound(x, x + n, s) - x - 1;    // 왼쪽에서 처음 만날 점프대
        if (i < 0 || t <= s - x[i]) {
            printf("%lld\n", s - t);                 // 만나기 전에 시간이 끝나요
            continue;
        }
        t -= s - x[i];
        for (int k = 18; k >= 0; k--)
            if (time_[k][i] <= t) {
                t -= time_[k][i];
                i = to_[k][i];
            }
        // 이제 i번 점프대에서 남은 시간만큼 직접 움직여요
        ll power = p[i];
        while (t > 1 + power) {
            t -= 1 + power;
            power *= 2;
        }
        if (t == 0) printf("%lld\n", x[i]);
        else printf("%lld\n", x[i] + power - (t - 1));
    }
    return 0;
}
