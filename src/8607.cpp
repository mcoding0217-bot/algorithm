#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;

int s[200005], c[200005];
int top_[1 << 20];       // 이 칸에서 가장 많이 겹친 수
int add_[1 << 20];       // 이 칸 전체에 더한 수

// l부터 r까지 1을 더해요
void add(int node, int a, int b, int l, int r) {
    if (r < a || b < l) return;
    if (l <= a && b <= r) {
        top_[node]++;
        add_[node]++;
        return;
    }
    int mid = (a + b) / 2;
    add(node * 2, a, mid, l, r);
    add(node * 2 + 1, mid + 1, b, l, r);
    top_[node] = max(top_[node * 2], top_[node * 2 + 1]) + add_[node];
}

int main() {
    int n;
    scanf("%d", &n);
    vector<int> xs;
    for (int i = 0; i < n; i++) {
        scanf("%d %d", &s[i], &c[i]);
        xs.push_back(s[i]);
        xs.push_back(c[i]);
    }
    // 큰 수를 작은 등수로 바꿔요
    sort(xs.begin(), xs.end());
    xs.erase(unique(xs.begin(), xs.end()), xs.end());

    int size = xs.size();
    for (int i = 0; i < n; i++) {
        int l = lower_bound(xs.begin(), xs.end(), c[i]) - xs.begin();
        int r = lower_bound(xs.begin(), xs.end(), s[i]) - xs.begin();
        add(1, 0, size - 1, l + 1, r);     // 용량보다 크고 크기 이하인 곳
        printf("%d\n", top_[1]);           // 가장 많이 겹친 수가 답
    }
    return 0;
}
