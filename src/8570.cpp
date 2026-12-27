#include <cstdio>
#include <vector>
#include <queue>
#include <functional>
using namespace std;

typedef long long ll;
const ll INF = 4000000000000000000LL;

int main() {
    int n, m;
    scanf("%d %d", &n, &m);
    vector<vector<pair<int, ll> > > road(n + 1);
    for (int i = 0; i < m; i++) {
        int x, y;
        ll t;
        scanf("%d %d %lld", &x, &y, &t);
        road[x].push_back(make_pair(y, t));
    }
    vector<int> window(n + 1);
    for (int i = 1; i <= n; i++) scanf("%d", &window[i]);
    ll a, b;
    scanf("%lld %lld", &a, &b);

    vector<ll> dist(n + 1, INF);   // 눈을 감은 뒤 몇 초 만에 갈 수 있나
    vector<bool> safe(n + 1, false);
    vector<int> start(1, 1);       // 이번에 새로 출발하는 안전한 건물
    safe[1] = true;

    for (ll round = 0; !start.empty(); round++) {
        // 안전한 건물에서 0초에 출발하는 다익스트라
        priority_queue<pair<ll, int>, vector<pair<ll, int> >, greater<pair<ll, int> > > pq;
        for (int s : start) {
            dist[s] = 0;
            pq.push(make_pair(0LL, s));
        }
        start.clear();

        while (!pq.empty()) {
            ll now = pq.top().first;
            int u = pq.top().second;
            pq.pop();
            if (now > dist[u]) continue;
            if (window[u] == 0 && !safe[u]) {
                safe[u] = true;             // 창문이 없으니 숨을 수 있어요
                start.push_back(u);         // 다음번에는 여기서 출발해요
            }
            for (auto &r : road[u]) {
                ll t = now + r.second;
                if (t <= a && t < dist[r.first]) {   // 눈을 뜨기 전에 도착해야 해요
                    dist[r.first] = t;
                    pq.push(make_pair(t, r.first));
                }
            }
        }

        if (dist[n] <= a) {
            printf("%lld\n", round * (a + b) + dist[n]);
            return 0;
        }
    }
    printf("-1\n");
    return 0;
}
