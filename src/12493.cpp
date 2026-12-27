#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;

const int MAX = 300005;
int n, d;
int x[MAX];
int answer[MAX];
int seg[1 << 20];             // 구간에서 가장 작은 번호를 찾는 표
int tree_[MAX];               // 개수를 세는 표 (펜윅 트리)
int up[MAX];                  // 다음 최고 발판
int above[MAX];               // 너무 높아서 못 가는 발판 수
int from_[MAX], to_[MAX];     // 높이를 순위로 바꾼 값
vector<int> later[MAX];
const int SIZE = 1 << 19;

int firstIndex(int l, int r) {         // 순위 l~r에서 가장 작은 번호
    int res = n + 1;
    for (l += SIZE, r += SIZE; l <= r; l >>= 1, r >>= 1) {
        if (l & 1) res = min(res, seg[l++]);
        if (!(r & 1)) res = min(res, seg[r--]);
    }
    return res;
}
void add(int i) { for (; i > 0; i -= i & -i) tree_[i]++; }
int countAbove(int i) {                // 순위가 i보다 큰 것의 개수
    int s = 0;
    for (i++; i <= n; i += i & -i) s += tree_[i];
    return s;
}

// 위쪽으로 놓치는 발판 수를 answer에서 빼요
void solve() {
    vector<int> v(x + 1, x + n + 1);
    sort(v.begin(), v.end());
    fill(seg, seg + 2 * SIZE, n + 1);
    fill(tree_, tree_ + n + 1, 0);
    for (int i = 1; i <= n + 1; i++) later[i].clear();

    // 1. 뒤에서부터 다음 최고 발판을 찾아요
    for (int i = n; i >= 1; i--) {
        from_[i] = upper_bound(v.begin(), v.end(), x[i]) - v.begin();      // 내 순위
        to_[i] = upper_bound(v.begin(), v.end(), x[i] + d) - v.begin();    // 갈 수 있는 끝
        up[i] = from_[i] < to_[i] ? firstIndex(from_[i] + 1, to_[i]) : n + 1;
        later[up[i]].push_back(i);
        for (int p = from_[i] + SIZE; p > 0; p >>= 1) seg[p] = min(seg[p], i);
    }

    // 2. 뒤에서부터 못 가는 발판 수를 세요
    above[n + 1] = 0;
    for (int i = n; i >= 1; i--) {
        // i와 up[i] 사이에서 너무 높은 발판 수 = (i 뒤 전체) - (up[i]부터 뒤)
        int c = countAbove(to_[i]);
        above[i] += c + (up[i] <= n ? above[up[i]] : 0);
        answer[i] -= above[i];
        add(from_[i]);
        for (int p : later[i]) above[p] = -countAbove(to_[p]);
    }
}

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
    d = readNum();
    for (int i = 1; i <= n; i++) {
        x[i] = readNum();
        answer[i] = n - i + 1;         // 나와 내 뒤의 모든 발판
    }

    solve();                                        // 너무 높은 발판 빼기
    for (int i = 1; i <= n; i++) { x[i] = -x[i]; above[i] = 0; }
    solve();                                        // 뒤집어서 너무 낮은 발판 빼기

    for (int i = 1; i <= n; i++) printf("%d ", answer[i]);
    printf("\n");
    return 0;
}
