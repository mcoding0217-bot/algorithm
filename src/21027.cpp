#include <cstdio>
#include <vector>
#include <queue>
using namespace std;

vector<int> likes[200005];   // likes[i] = i번 학생이 좋아하는 간식들
vector<int> fans[200005];    // fans[s]  = s번 간식을 좋아하는 학생들
int remain_[200005];         // 방에 남은 간식 중 내가 좋아하는 것의 개수
bool taken[200005];          // 이미 가져간 간식인가?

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
    int n;
    n = readNum();
    for (int i = 1; i <= n; i++) {
        int c;
        c = readNum();
        remain_[i] = c;
        for (int j = 0; j < c; j++) {
            int s;
            s = readNum();
            likes[i].push_back(s);
            fans[s].push_back(i);
        }
    }

    // 좋아하는 간식이 딱 1개 남은 학생을 줄 세워요
    queue<int> q;
    for (int i = 1; i <= n; i++)
        if (remain_[i] == 1) q.push(i);

    vector<int> order;
    while (!q.empty()) {
        int i = q.front();
        q.pop();
        if (remain_[i] != 1) break;        // 간식을 빼앗겼어요 -> 불가능

        order.push_back(i);
        for (int s : likes[i]) {
            if (taken[s]) continue;
            taken[s] = true;               // 이 간식을 가져가요
            for (int f : fans[s]) {
                remain_[f]--;
                if (remain_[f] == 1) q.push(f);
            }
        }
    }

    if ((int)order.size() < n) {
        printf("-1\n");
    } else {
        for (int i : order) printf("%d ", i);
        printf("\n");
    }
    return 0;
}
