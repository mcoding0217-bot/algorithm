#include <cstdio>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;

typedef long long ll;
const int MAX = 1000005;
const ll NONE = -4000000000000000000LL;
ll s[MAX];               // s[i] = 앞에서부터 i개의 합
ll best[MAX];            // best[len] = 길이가 len인 구간의 큰 합
int L[MAX], R[MAX];      // 왼쪽, 오른쪽에서 쓸모 있는 점들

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

// 기울기 (y1/x1)이 (y2/x2)보다 큰가요?
bool steeper(ll y1, ll x1, ll y2, ll x2) {
    return (__int128)y1 * x2 > (__int128)y2 * x1;
}

void solve(int l, int r) {
    if (l == r) return;
    int mid = (l + r) / 2;
    solve(l, mid);
    solve(mid + 1, r);

    // 왼쪽 점들은 아래쪽 테두리만, 오른쪽 점들은 위쪽 테두리만 남겨요
    int a = 0, b = 0;
    for (int i = l; i <= mid; i++) {
        while (a >= 2 && !steeper(s[i] - s[L[a-1]], i - L[a-1], s[L[a-1]] - s[L[a-2]], L[a-1] - L[a-2])) a--;
        L[a++] = i;
    }
    for (int i = mid + 1; i <= r; i++) {
        while (b >= 2 && !steeper(s[R[b-1]] - s[R[b-2]], R[b-1] - R[b-2], s[i] - s[R[b-1]], i - R[b-1])) b--;
        R[b++] = i;
    }

    // 가장 짧은 구간에서 시작해, 더 많이 늘어나는 쪽으로 넓혀요
    int i = a - 1, j = 0;
    while (true) {
        int len = R[j] - L[i];
        best[len] = max(best[len], s[R[j]] - s[L[i]]);
        if (i == 0 && j == b - 1) break;
        if (i == 0) j++;
        else if (j == b - 1) i--;
        else if (steeper(s[R[j+1]] - s[R[j]], R[j+1] - R[j], s[L[i]] - s[L[i-1]], L[i] - L[i-1])) j++;
        else i--;
    }
}

int main() {
    int n = readNum(), q = readNum();
    for (int i = 1; i <= n; i++) s[i] = s[i - 1] + readNum();
    for (int i = 1; i <= n; i++) best[i] = NONE;
    solve(0, n);

    // 길이별 점에서도 위쪽 테두리만 남겨요
    vector<int> h;
    for (int len = 1; len <= n; len++) {
        if (best[len] == NONE) continue;
        while (h.size() >= 2) {
            int y = h.back(), x = h[h.size() - 2];
            if (steeper(best[y] - best[x], y - x, best[len] - best[y], len - y)) break;
            h.pop_back();
        }
        h.push_back(len);
    }

    string out;
    while (q--) {
        ll x = readNum();
        // 다음 길이가 더 좋은 동안 오른쪽으로 (이분 탐색)
        int lo = 0, hi = h.size() - 1;
        while (lo < hi) {
            int mid = (lo + hi) / 2;
            if (best[h[mid]] + h[mid] * x < best[h[mid + 1]] + h[mid + 1] * x) lo = mid + 1;
            else hi = mid;
        }
        out += to_string(best[h[lo]] + h[lo] * x);
        out += '\n';
    }
    fputs(out.c_str(), stdout);
    return 0;
}
