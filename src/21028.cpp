#include <cstdio>
#include <vector>
#include <queue>
#include <algorithm>
using namespace std;

typedef long long ll;
const ll INF = 2000000000000000000LL;

vector<pair<int, ll> > road[200005];  // (이웃 방, 통로 개수)
ll power_[200005];   // 이 방에서 이길 수 있는 가장 큰 k
ll sum_[200005];     // 힘이 정해진 방으로 가는 통로 개수
bool done_[200005];  // 힘이 정해졌나?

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
    int n, m, q;
    n = readNum();
    m = readNum();
    q = readNum();

    priority_queue<pair<ll, int> > pq;    // 힘이 큰 방부터 꺼내요
    for (int i = 1; i <= n; i++) {
        int e;
        e = readNum();
        if (e == 1) {                     // 출구는 k가 얼마든 이겨요
            power_[i] = INF;
            pq.push(make_pair(INF, i));
        }
    }
    for (int i = 0; i < m; i++) {
        int a, b;
        ll c;
        a = readNum();
        b = readNum();
        c = readNum();
        road[a].push_back(make_pair(b, c));
        road[b].push_back(make_pair(a, c));
    }

    while (!pq.empty()) {
        int y = pq.top().second;
        pq.pop();
        if (done_[y]) continue;
        done_[y] = true;                  // y번 방의 힘 확정!

        for (auto &r : road[y]) {
            int x = r.first;
            if (done_[x]) continue;
            sum_[x] += r.second;          // 좋은 통로가 늘었어요
            ll k = min(power_[y], sum_[x]);
            if (k > power_[x]) {
                power_[x] = k;
                pq.push(make_pair(k, x));
            }
        }
    }

    while (q--) {
        int s;
        ll k;
        s = readNum();
        k = readNum();
        puts(k <= power_[s] ? "YES" : "NO");
    }
    return 0;
}
