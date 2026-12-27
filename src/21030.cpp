#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;

const int MAX = 200005;
int n, q;
int a[MAX];
int f[MAX];             // f[i] = i번 수가 사라지는 때 (몇 번째 변화)
int R[18][MAX];         // 오른쪽의 더 큰 수로 1, 2, 4, 8...번 점프한 곳
int L[18][MAX];         // 왼쪽의 더 큰 수로 점프한 곳
int tree_[MAX];         // 개수를 빨리 세는 표 (펜윅 트리)
vector<int> bucket_[MAX], ask_[MAX];
int l[MAX], r[MAX], ans[MAX];

void add(int i) { for (; i <= n; i += i & -i) tree_[i]++; }
int sum(int i) { int s = 0; for (; i > 0; i -= i & -i) s += tree_[i]; return s; }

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
    q = readNum();
    for (int i = 1; i <= n; i++) a[i] = readNum();

    // 스택으로 양쪽의 더 큰 수와 사라지는 때를 구해요
    // 없으면 왼쪽은 0, 오른쪽은 n+1
    vector<int> st;
    for (int i = 1; i <= n + 1; i++) {
        int t = 0;                          // i 왼쪽의 작은 수가 모두 사라지는 때
        while (!st.empty() && (i == n + 1 || a[st.back()] < a[i])) {
            int k = st.back();
            st.pop_back();
            f[k] = max(f[k], t + 1);        // 오른쪽 작은 수들 다음에 사라져요
            t = f[k];
            R[0][k] = i;
        }
        if (i <= n) {
            f[i] = t + 1;                   // 왼쪽 작은 수들 다음에 사라져요
            L[0][i] = st.empty() ? 0 : st.back();
            st.push_back(i);
        }
    }

    R[0][n + 1] = n + 1;
    for (int k = 1; k < 18; k++)
        for (int i = 0; i <= n + 1; i++) {
            R[k][i] = R[k - 1][R[k - 1][i]];
            L[k][i] = L[k - 1][L[k - 1][i]];
        }

    for (int i = 1; i <= n; i++) bucket_[f[i]].push_back(i);
    for (int i = 0; i < q; i++) {
        int t;
        l[i] = readNum();
        r[i] = readNum();
        t = readNum();
        ask_[t].push_back(i);
    }

    f[0] = f[n + 1] = n + 5;                // 울타리는 사라지지 않아요
    for (int t = 1; t <= n; t++) {
        for (int i : bucket_[t]) add(i);    // t번째에 사라지는 수를 표시
        for (int id : ask_[t]) {
            int lo = l[id], hi = r[id];
            int gone = sum(hi) - sum(lo - 1);

            // 구간 안에서는 살아남는 수를 다시 빼요
            // (1) lo에서 오른쪽으로 점점 커지는 수들
            int x = lo;
            if (f[x] <= t) {
                gone--;
                for (int k = 17; k >= 0; k--) {
                    int y = R[k][x];
                    if (y <= hi && f[y] <= t) { x = y; gone -= 1 << k; }
                }
            }
            // (2) hi에서 왼쪽으로 점점 커지는 수들
            int z = hi;
            if (f[z] <= t) {
                gone--;
                for (int k = 17; k >= 0; k--) {
                    int y = L[k][z];
                    if (y >= lo && f[y] <= t) { z = y; gone -= 1 << k; }
                }
            }
            // 가장 큰 수를 두 번 뺐으면 한 번 돌려줘요
            if (x == z && f[x] <= t) gone++;

            ans[id] = (hi - lo + 1) - gone;
        }
    }
    for (int i = 0; i < q; i++) printf("%d\n", ans[i]);
    return 0;
}
