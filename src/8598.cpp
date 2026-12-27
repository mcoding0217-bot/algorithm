#include <cstdio>
#include <vector>
#include <set>
#include <algorithm>
using namespace std;

typedef long long ll;
const int MAX = 300005;
int n, k;
int parent_[MAX];
ll w[MAX], answer[MAX];
multiset<ll> gain[MAX];   // 도로를 하나 더 허락할 때마다 늘어나는 돈들
ll total[MAX];            // gain에 든 수의 합

// B를 A에 합쳐요. 언제나 짧은 쪽을 긴 쪽에 합쳐요
void join(int x, int y) {
    if (gain[x].size() < gain[y].size()) {
        swap(gain[x], gain[y]);
        swap(total[x], total[y]);
    }
    multiset<ll> &A = gain[x], &B = gain[y];
    int a = A.size(), b = B.size();
    if (b == 0) return;

    vector<ll> big(1, 0), small(1, 0);     // 큰 수부터 1번, 2번...
    small.insert(small.end(), B.rbegin(), B.rend());

    // A의 앞쪽 b개와, 상대 때문에 줄어들 뒤쪽 수를 꺼내요
    for (int i = 1; i <= b; i++) {
        multiset<ll>::iterator it = A.end();
        --it;
        big.push_back(*it);
        A.erase(it);
    }
    vector<ll> tail;                       // 뒤쪽 수 (작은 것부터)
    int from = max(b + 1, k + 1 - b);
    for (int i = a; i >= from; i--) {
        tail.push_back(*A.begin());
        A.erase(A.begin());
    }

    vector<ll> made;
    for (int i = 1; i <= b; i++) {
        int other = k + 1 - i;             // 상대가 양보할 자리
        if (i < other) made.push_back(big[i] + small[i]);
        else if (i == other) made.push_back(max(big[i], small[i]));
        else made.push_back(max(big[i] - small[other], small[i] - big[other]));
    }
    for (int i = 0; i < (int)tail.size(); i++)
        made.push_back(tail[i] - small[k + 1 - (a - i)]);

    total[x] += total[y];
    for (int i = 1; i <= b; i++) total[x] -= big[i] + small[i];
    for (ll v : tail) total[x] -= v;
    for (ll v : made)
        if (v > 0) {
            A.insert(v);
            total[x] += v;
        }
    B.clear();
}

int main() {
    scanf("%d %d", &n, &k);
    for (int i = 2; i <= n; i++) scanf("%d %lld", &parent_[i], &w[i]);

    // 번호가 큰 도시부터 보면 아래쪽 도시가 먼저 끝나요
    for (int i = n; i >= 1; i--) {
        answer[i] = total[i];
        if (i == 1) break;
        gain[i].insert(w[i]);              // 위로 가는 도로를 넣어요
        total[i] += w[i];
        if ((int)gain[i].size() > k) {     // K개가 넘으면 가장 작은 것을 버려요
            total[i] -= *gain[i].begin();
            gain[i].erase(gain[i].begin());
        }
        join(parent_[i], i);
    }
    for (int i = 1; i <= n; i++) printf("%lld\n", answer[i]);
    return 0;
}
