#include <cstdio>
#include <algorithm>
using namespace std;

typedef long long ll;
const int MAX = 300005;
int n;
ll a[MAX], len_[MAX];
int up[19][MAX];         // up[k][v] = v에서 위로 2의 k제곱 칸 올라간 쉼터
int depth_[MAX];
ll dist_[MAX];           // 꼭대기(N번)에서의 거리
int team[MAX];           // 묶음의 대표
int endA[MAX], endB[MAX];// 묶음에서 가장 먼 두 쉼터
int order_[MAX];

int find(int x) {
    while (team[x] != x) x = team[x] = team[team[x]];
    return x;
}

// 두 쉼터 사이의 거리
ll dist(int u, int v) {
    int x = u, y = v;
    if (depth_[x] < depth_[y]) swap(x, y);
    for (int k = 18; k >= 0; k--)
        if (depth_[x] - (1 << k) >= depth_[y]) x = up[k][x];
    if (x != y) {
        for (int k = 18; k >= 0; k--)
            if (up[k][x] != up[k][y]) { x = up[k][x]; y = up[k][y]; }
        x = up[0][x];
    }
    return dist_[u] + dist_[v] - 2 * dist_[x];
}

ll crowd(int j) { return max(a[j], a[up[0][j]]); }   // 산책로 양끝의 큰 밀집도
bool cmp(int x, int y) { return crowd(x) < crowd(y); }

// 입력이 아주 많아서 scanf보다 빠르게 읽어요
ll readNum() {
    int c = getchar();
    while (c < '0') c = getchar();
    ll v = 0;
    while (c >= '0') {
        v = v * 10 + (c - '0');
        c = getchar();
    }
    return v;
}

int main() {
    n = readNum();
    for (int i = 1; i <= n; i++) a[i] = readNum();
    for (int j = 1; j < n; j++) up[0][j] = readNum();
    for (int j = 1; j < n; j++) len_[j] = readNum();

    // C[j]는 언제나 j보다 커서, 큰 번호부터 보면 부모가 먼저예요
    up[0][n] = n;
    for (int k = 1; k < 19; k++)
        for (int v = 1; v <= n; v++) up[k][v] = up[k - 1][up[k - 1][v]];
    for (int j = n - 1; j >= 1; j--) {
        depth_[j] = depth_[up[0][j]] + 1;
        dist_[j] = dist_[up[0][j]] + len_[j];
    }

    for (int v = 1; v <= n; v++) team[v] = endA[v] = endB[v] = v;
    for (int j = 1; j < n; j++) order_[j] = j;
    sort(order_ + 1, order_ + n, cmp);        // 한적한 산책로부터

    ll best = -2000000000000000000LL;
    int ansA = 0, ansB = 0;
    for (int i = 1; i < n; i++) {
        int j = order_[i];
        int p = find(j), q = find(up[0][j]);

        // 합친 묶음에서 가장 먼 두 쉼터는 끝점 4개 중에 있어요
        int c[4] = {endA[p], endB[p], endA[q], endB[q]};
        ll far = -1;
        int fa = 0, fb = 0;
        for (int x = 0; x < 4; x++)
            for (int y = x + 1; y < 4; y++) {
                ll d = dist(c[x], c[y]);
                if (d > far) { far = d; fa = c[x]; fb = c[y]; }
            }
        team[q] = p;
        endA[p] = fa;
        endB[p] = fb;

        if (far - crowd(j) > best) {
            best = far - crowd(j);
            ansA = fa;
            ansB = fb;
        }
    }
    printf("%d %d\n", ansA, ansB);
    return 0;
}
