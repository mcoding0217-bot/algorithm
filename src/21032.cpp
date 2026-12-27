#include <cstdio>
#include <vector>
#include <queue>
#include <algorithm>
using namespace std;

struct Edge { int to, cap; };
vector<Edge> e;
vector<int> g[1100];
int level_[1100], it_[1100];
int S = 0, E = 1, cntNode = 2;      // S: 켜짐 쪽, E: 꺼짐 쪽

// u와 v의 상태가 다르면 w만큼 손해 (한 방향이면 back = 0)
void link(int u, int v, int w, int back) {
    if (u == v) return;
    g[u].push_back(e.size()); e.push_back({v, w});
    g[v].push_back(e.size()); e.push_back({u, back});
}

bool bfs() {
    fill(level_, level_ + cntNode, -1);
    queue<int> q;
    q.push(S);
    level_[S] = 0;
    while (!q.empty()) {
        int u = q.front(); q.pop();
        for (int id : g[u])
            if (e[id].cap > 0 && level_[e[id].to] < 0) {
                level_[e[id].to] = level_[u] + 1;
                q.push(e[id].to);
            }
    }
    return level_[E] >= 0;
}

int dfs(int u, int flow) {
    if (u == E) return flow;
    for (int &i = it_[u]; i < (int)g[u].size(); i++) {
        int id = g[u][i], v = e[id].to;
        if (e[id].cap > 0 && level_[v] == level_[u] + 1) {
            int got = dfs(v, min(flow, e[id].cap));
            if (got > 0) {
                e[id].cap -= got;
                e[id ^ 1].cap += got;
                return got;
            }
        }
    }
    return 0;
}

struct Worker { int a, b, c, id; };
struct Part { int from, to, node; };    // 숙련도 from~to 구간의 스위치

int main() {
    int n, t;
    scanf("%d %d", &n, &t);
    vector<vector<Worker> > day(t + 2);
    for (int i = 1; i <= n; i++) {
        int a, b, c, d;
        scanf("%d %d %d %d", &a, &b, &c, &d);
        day[d].push_back({a, b, c, i});
    }

    vector<vector<Part> > part(t + 2);
    vector<int> before(n + 1), after(n + 1);   // 지원자 앞, 뒤의 스위치
    vector<int> gain(1100, 0);                 // 스위치를 켤 때의 이익
    for (int d = 0; d <= t + 1; d++) {
        vector<Worker> &w = day[d];
        sort(w.begin(), w.end(), [](const Worker &x, const Worker &y) { return x.a < y.a; });
        int from = -1, node = E;               // 맨 앞 구간은 꺼짐
        for (int i = 0; i < (int)w.size(); i++) {
            part[d].push_back({from, w[i].a, node});
            before[w[i].id] = node;
            node = (i + 1 < (int)w.size()) ? cntNode++ : E;   // 맨 뒤도 꺼짐
            after[w[i].id] = node;
            from = w[i].a;
            gain[before[w[i].id]] += w[i].b;   // 켜짐 -> 꺼짐: +B
            gain[after[w[i].id]] -= w[i].b;    // 꺼짐 -> 켜짐: -B
            link(before[w[i].id], after[w[i].id], w[i].c, w[i].c);
        }
        part[d].push_back({from, 1001, node});
    }

    // 이웃한 두 날의 스위치가 다르면 겹친 길이만큼 야간 수당
    for (int d = 0; d <= t; d++) {
        size_t i = 0, j = 0;
        while (i < part[d].size() && j < part[d + 1].size()) {
            Part &p = part[d][i], &q = part[d + 1][j];
            int len = min(p.to, q.to) - max(p.from, q.from);
            if (len > 0) link(p.node, q.node, len, len);
            if (p.to < q.to) i++;
            else j++;
        }
    }

    int answer = 0;
    for (int v = 2; v < cntNode; v++) {
        if (gain[v] > 0) { answer += gain[v]; link(S, v, gain[v], 0); }
        if (gain[v] < 0) link(v, E, -gain[v], 0);
    }

    // 최대 유량 = 최소 손해
    while (bfs()) {
        fill(it_, it_ + cntNode, 0);
        int f;
        while ((f = dfs(S, 1000000000)) > 0) answer -= f;
    }

    // 마지막 bfs에서 닿은 스위치가 켜진 스위치예요
    vector<int> hire;
    for (int i = 1; i <= n; i++)
        if ((level_[before[i]] >= 0) != (level_[after[i]] >= 0)) hire.push_back(i);

    printf("%d\n%d\n", answer, (int)hire.size());
    for (int i : hire) printf("%d ", i);
    printf("\n");
    return 0;
}
