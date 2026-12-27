#include <cstdio>
#include <string>
#include <vector>
#include <algorithm>
using namespace std;

int n, m;
int a[3005], b[3005];
int posA[3005];           // posA[v] = 수열 A에서 v의 자리
int posB[3005];           // posB[v] = 수열 B에서 v의 자리 (0이면 없는 수)
vector<int> group_[3005]; // group_[q] = B의 q번째 수 바로 앞에서 사라질 수들

int main() {
    scanf("%d %d", &n, &m);
    for (int i = 1; i <= n; i++) { scanf("%d", &a[i]); posA[a[i]] = i; }
    for (int i = 1; i <= m; i++) { scanf("%d", &b[i]); posB[b[i]] = i; }

    // 검사 1. 큰 수가 앞에 있던 두 수는 순서를 바꿀 수 없어요
    for (int i = 1; i <= m; i++)
        for (int j = i + 1; j <= m; j++)
            if (b[i] < b[j] && posA[b[i]] > posA[b[j]]) {
                puts("NO");
                return 0;
            }

    // 검사 2. 사라질 수 v마다 v를 없애 줄 더 작은 수를 찾아요
    for (int v = n; v >= 1; v--) {        // 큰 수부터 -> 묶음 안이 내림차순
        if (posB[v]) continue;
        int p = 0;                        // v가 넘을 수 없는 마지막 수의 자리
        for (int i = 1; i <= m; i++)
            if (b[i] > v && posA[b[i]] < posA[v]) p = i;
        int q = p + 1;
        while (q <= m && b[q] > v) q++;   // 그 뒤에서 처음 만나는 작은 수
        if (q > m) {
            puts("NO");
            return 0;
        }
        group_[q].push_back(v);
    }

    // 중간 목표 C: 사라질 수를 자기를 없애 줄 수 앞에 끼워 넣어요
    vector<int> c;
    for (int q = 1; q <= m; q++) {
        for (int v : group_[q]) c.push_back(v);
        c.push_back(b[q]);
    }

    vector<pair<int, int> > op;
    // 1단계. 교환 연산으로 A를 C로 만들어요
    vector<int> x(a + 1, a + n + 1);
    for (int i = 0; i < n; i++) {
        int j = i;
        while (x[j] != c[i]) j++;
        for (; j > i; j--) {
            swap(x[j - 1], x[j]);
            op.push_back(make_pair(1, j));
        }
    }
    // 2단계. 합치기 연산으로 사라질 수를 없애요
    int where = 1;
    for (int v : c) {
        if (posB[v]) where++;
        else op.push_back(make_pair(2, where));
    }

    vector<string> num(n + 1);            // 숫자를 글자로 미리 바꿔 둬요
    for (int i = 1; i <= n; i++) {
        for (int v = i; v > 0; v /= 10) num[i] = char('0' + v % 10) + num[i];
    }
    // 출력이 아주 많을 수 있어서 한 글로 모아 한 번에 써요
    printf("YES\n%d\n", (int)op.size());
    string out;
    for (auto &o : op) {
        out += (o.first == 1) ? "1 " : "2 ";
        out += num[o.second];
        out += '\n';
    }
    fputs(out.c_str(), stdout);
    return 0;
}
