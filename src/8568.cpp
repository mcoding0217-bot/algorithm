#include <iostream>
#include <string>
#include <algorithm>
using namespace std;

const int BIG = 1000000000;

int main() {
    int n;
    string a, b;
    int p1, p3, p5, pp;
    cin >> n >> a >> b >> p1 >> p3 >> p5 >> pp;

    int days[4] = {0, 1, 3, 5};        // 안 사기, 1일권, 3일권, 5일권
    int price[4] = {0, p1, p3, p5};

    // now[i][j] = 한국이 표가 i일, 정올이 표가 j일 남았을 때 가장 적은 돈
    int now[6][6], next_[6][6];
    for (auto &r : now) for (int &v : r) v = BIG;
    now[0][0] = 0;

    for (int d = 0; d < n; d++) {
        for (auto &r : next_) for (int &v : r) v = BIG;

        for (int i = 0; i < 6; i++)
            for (int j = 0; j < 6; j++) {
                if (now[i][j] == BIG) continue;
                // 오늘 살 표를 모두 해 봐요 (x: 한국이, y: 정올이, k: 묶음권)
                for (int x = 0; x < 4; x++)
                    for (int y = 0; y < 4; y++)
                        for (int k = 0; k < 2; k++) {
                            int l = max(max(i, days[x]), k * 4);
                            int r = max(max(j, days[y]), k * 4);
                            if (a[d] == '1' && l == 0) continue;   // 표가 없어요
                            if (b[d] == '1' && r == 0) continue;
                            int cost = now[i][j] + price[x] + price[y] + k * pp;
                            int nl = max(l - 1, 0), nr = max(r - 1, 0);
                            next_[nl][nr] = min(next_[nl][nr], cost);
                        }
            }
        swap(now, next_);
    }

    int answer = BIG;
    for (auto &r : now) for (int v : r) answer = min(answer, v);
    cout << answer << "\n";
    return 0;
}
