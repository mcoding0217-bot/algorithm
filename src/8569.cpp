#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;

const int MAX = 300005;
int n, q;
long long d[MAX];
int rank_[MAX];               // rank_[i] = i번 더미가 몇 번째로 튼튼한가
long long sumTree[MAX];       // 방어력 합을 빨리 구하는 표 (펜윅 트리)
int cntTree[MAX];             // 개수를 빨리 구하는 표
vector<pair<int, long long> > ask_[MAX];   // 위치마다 (질문 번호, 화살 힘)
int answer[MAX];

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

int main() {
    n = readNum();
    q = readNum();
    vector<int> order(n);
    for (int i = 1; i <= n; i++) {
        d[i] = readNum();
        order[i - 1] = i;
    }
    // 튼튼한 순서로 등수를 매겨요
    sort(order.begin(), order.end(), [](int x, int y) {
        return d[x] != d[y] ? d[x] > d[y] : x < y;
    });
    for (int i = 0; i < n; i++) rank_[order[i]] = i + 1;

    for (int j = 0; j < q; j++) {
        int x = readNum();
        long long p = readNum();
        ask_[x].push_back(make_pair(j, p));
    }

    long long total = 0;
    for (int x = 1; x <= n; x++) {
        // x번 더미를 자기 등수 자리에 넣어요
        total += d[x];
        for (int i = rank_[x]; i <= n; i += i & -i) {
            sumTree[i] += d[x];
            cntTree[i]++;
        }
        // 위치 x에 대한 질문에 답해요
        for (auto &a : ask_[x]) {
            if (total < a.second) {
                answer[a.first] = -1;
                continue;
            }
            // 합이 화살 힘보다 작은 동안 앞 등수부터 크게 건너뛰어요
            int pos = 0, count = 0;
            long long sum = 0;
            for (int step = 1 << 18; step > 0; step >>= 1) {
                if (pos + step <= n && sum + sumTree[pos + step] < a.second) {
                    pos += step;
                    sum += sumTree[pos];
                    count += cntTree[pos];
                }
            }
            answer[a.first] = count + 1;      // 하나만 더 놓으면 막아요
        }
    }
    for (int j = 0; j < q; j++) printf("%d\n", answer[j]);
    return 0;
}
