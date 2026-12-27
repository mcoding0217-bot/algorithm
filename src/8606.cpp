#include <cstdio>
#include <vector>
#include <queue>
#include <algorithm>
using namespace std;

int n, m;
int u[125000], v[125000];
int answer[125000];
int d[505][505];            // d[a][b] = a에서 b까지 가장 적은 통행료
vector<int> road[505];

int main() {
    scanf("%d %d", &n, &m);
    for (int i = 0; i < m; i++) {
        scanf("%d %d", &u[i], &v[i]);
        road[u[i]].push_back(v[i]);
        road[v[i]].push_back(u[i]);
    }

    // 1. 마지막 날: 모든 도로가 1원이에요. 건물마다 BFS를 해요
    int total = 0;
    for (int s = 1; s <= n; s++) {
        fill(d[s] + 1, d[s] + n + 1, -1);
        d[s][s] = 0;
        queue<int> q;
        q.push(s);
        while (!q.empty()) {
            int x = q.front();
            q.pop();
            total += d[s][x];
            for (int y : road[x])
                if (d[s][y] < 0) {
                    d[s][y] = d[s][x] + 1;
                    q.push(y);
                }
        }
    }

    // 2. 시간을 거꾸로! 도로를 하나씩 무료로 되돌려요
    for (int i = m - 1; i >= 0; i--) {
        answer[i] = total;
        int p = u[i], q = v[i];
        if (d[p][q] == 0) continue;        // 벌써 무료로 오갈 수 있어요

        vector<int> fromP(d[p], d[p] + n + 1), fromQ(d[q], d[q] + n + 1);
        for (int a = 1; a <= n; a++) {
            int ap = fromP[a], aq = fromQ[a];
            if (ap == aq) continue;        // p와 q가 똑같이 가까우면 그대로예요
            for (int b = 1; b <= n; b++) {
                // 무료 도로 p-q를 지나는 길이 더 싼가요?
                int w = min(ap + fromQ[b], aq + fromP[b]);
                if (w < d[a][b]) {
                    total -= d[a][b] - w;  // 싸진 만큼 빼요
                    d[a][b] = w;
                }
            }
        }
    }

    for (int i = 0; i < m; i++) printf("%d\n", answer[i]);
    return 0;
}
