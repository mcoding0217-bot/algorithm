#include <cstdio>
#include <queue>
#include <vector>
#include <functional>
using namespace std;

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
    int n = readNum();
    long long p = readNum();

    // 가장 약한 허수아비가 맨 위에 오는 상자
    priority_queue<long long, vector<long long>, greater<long long> > box;
    long long sum = 0;                       // 상자 속 방어력의 합

    for (int i = 1; i <= n; i++) {
        long long a = readNum();
        box.push(a);
        sum += a;

        // 가장 약한 것을 빼도 화살을 막을 수 있으면 빼요
        while (sum - box.top() >= p) {
            sum -= box.top();
            box.pop();
        }

        if (sum >= p) printf("%d ", (int)box.size());
        else printf("-1 ");
    }
    printf("\n");
    return 0;
}
