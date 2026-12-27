#include <cstdio>
#include <algorithm>
using namespace std;

const int MAX = 200005;
int n, m;
int lo[18][MAX], hi[18][MAX];   // 2의 거듭제곱 길이 구간의 최솟값, 최댓값
int lg[MAX];
int nl[MAX], nh[MAX];

// 한 틈의 값으로 구간 표를 채워요
void build() {
    for (int k = 1; (1 << k) <= n - 1; k++)
        for (int g = 1; g + (1 << k) - 1 <= n - 1; g++) {
            lo[k][g] = min(lo[k - 1][g], lo[k - 1][g + (1 << (k - 1))]);
            hi[k][g] = max(hi[k - 1][g], hi[k - 1][g + (1 << (k - 1))]);
        }
}
int getLo(int l, int r) { int k = lg[r - l + 1]; return min(lo[k][l], lo[k][r - (1 << k) + 1]); }
int getHi(int l, int r) { int k = lg[r - l + 1]; return max(hi[k][l], hi[k][r - (1 << k) + 1]); }

// 입력이 아주 많아서 scanf보다 빠르게 읽어요
int readNum() {
    int c = getchar();
    while (c < '0') c = getchar();
    int v = 0;
    while (c >= '0') {
        v = v * 10 + (c - '0');
        c = getchar();
    }
    return v;
}

int main() {
    n = readNum();
    m = readNum();
    for (int i = 2; i <= n; i++) lg[i] = lg[i / 2] + 1;

    // g번 틈은 g번 칸과 g+1번 칸 사이예요
    // lo, hi는 그 틈에서 닿는 가장 왼쪽 틈과 오른쪽 틈이에요
    for (int g = 1; g < n; g++) lo[0][g] = hi[0][g] = g;
    for (int i = 0; i < m; i++) {
        int x, y;
        x = readNum();
        y = readNum();
        if (y < x) {                 // 왼쪽 점프는 Alice가 써요
            if (x < n) lo[0][x] = min(lo[0][x], y);
        } else {                     // 오른쪽 점프는 Bob이 써요
            if (x > 1) hi[0][x - 1] = max(hi[0][x - 1], y - 1);
        }
    }

    // 1번, 2번, 4번, 8번... 넓힌 결과를 차례로 구해요
    while (true) {
        build();
        bool changed = false;
        for (int g = 1; g < n; g++) {
            nl[g] = getLo(lo[0][g], hi[0][g]);
            nh[g] = getHi(lo[0][g], hi[0][g]);
        }
        for (int g = 1; g < n; g++) {
            if (nl[g] != lo[0][g] || nh[g] != hi[0][g]) changed = true;
            lo[0][g] = nl[g];
            hi[0][g] = nh[g];
        }
        if (!changed) break;         // 더 넓어지지 않으면 끝
    }

    int q;
    q = readNum();
    while (q--) {
        int a, b, c, d;
        a = readNum();
        b = readNum();
        c = readNum();
        d = readNum();
        int left = getLo(a, b - 1);         // Alice가 갈 수 있는 가장 왼쪽 칸
        int right = getHi(a, b - 1) + 1;    // Bob이 갈 수 있는 가장 오른쪽 칸
        puts(left <= c && d <= right ? "YES" : "NO");
    }
    return 0;
}
