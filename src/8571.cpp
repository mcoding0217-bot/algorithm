#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;

typedef long long ll;
const int MAX = 200005;
vector<pair<int, ll> > road[MAX];
int parent_[MAX];
ll dist_[MAX];        // 1번에서의 거리
ll place[MAX];        // 1번~N번 길의 어느 곳으로 이어지나
ll away[MAX];         // 그 길에서 얼마나 떨어져 있나
bool onPath[MAX];
ll l_[MAX], r_[MAX];  // 로봇이 덮는 구간
int type_[MAX], who[MAX];

vector<ll> xs;        // 구간의 끝점들
int cover_[1 << 20];  // 이 칸을 통째로 덮은 로봇 수
ll len_[1 << 20];     // 이 칸에서 덮인 길이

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

// 구간 [l, r]을 덮는 로봇 수를 v만큼 바꿔요
void change(int node, int s, int e, int l, int r, int v) {
    if (r <= s || e <= l) return;
    if (l <= s && e <= r) {
        cover_[node] += v;
    } else {
        int mid = (s + e) / 2;
        change(node * 2, s, mid, l, r, v);
        change(node * 2 + 1, mid, e, l, r, v);
    }
    if (cover_[node] > 0) len_[node] = xs[e] - xs[s];
    else if (e - s == 1) len_[node] = 0;
    else len_[node] = len_[node * 2] + len_[node * 2 + 1];
}

int main() {
    int n = readNum(), q = readNum();
    for (int i = 1; i < n; i++) {
        int u = readNum(), v = readNum();
        ll w = readNum();
        road[u].push_back(make_pair(v, w));
        road[v].push_back(make_pair(u, w));
    }

    // 1번에서 가까운 순서로 모든 센터를 방문해요
    vector<int> order(1, 1);
    for (int i = 0; i < (int)order.size(); i++) {
        int u = order[i];
        for (auto &r : road[u]) {
            if (r.first == parent_[u]) continue;
            parent_[r.first] = u;
            dist_[r.first] = dist_[u] + r.second;
            order.push_back(r.first);
        }
    }
    for (int v = n; v != 0; v = parent_[v]) onPath[v] = true;
    ll total = dist_[n];                       // 1번~N번 길의 길이

    for (int v : order) {
        if (onPath[v]) {
            place[v] = dist_[v];
        } else {
            place[v] = place[parent_[v]];
            away[v] = away[parent_[v]] + dist_[v] - dist_[parent_[v]];
        }
    }

    xs.push_back(0);
    xs.push_back(total);
    for (int j = 1; j <= q; j++) {
        type_[j] = readNum();
        if (type_[j] == 1) {
            int a = readNum();
            ll b = readNum() - away[a];        // 길까지 가고 남은 힘
            who[j] = j;
            l_[j] = r_[j] = 0;
            if (b > 0) {
                l_[j] = max(0LL, place[a] - b);
                r_[j] = min(total, place[a] + b);
            }
            xs.push_back(l_[j]);
            xs.push_back(r_[j]);
        } else {
            who[j] = readNum();
        }
    }
    sort(xs.begin(), xs.end());
    xs.erase(unique(xs.begin(), xs.end()), xs.end());

    int size = xs.size() - 1;
    for (int j = 1; j <= q; j++) {
        int k = who[j];
        int l = lower_bound(xs.begin(), xs.end(), l_[k]) - xs.begin();
        int r = lower_bound(xs.begin(), xs.end(), r_[k]) - xs.begin();
        if (l < r) change(1, 0, size, l, r, type_[j] == 1 ? 1 : -1);
        puts(len_[1] == total ? "YES" : "NO");
    }
    return 0;
}
