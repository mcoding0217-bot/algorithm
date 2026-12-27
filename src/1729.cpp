#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

long long W, H;

// 두 점을 잇는 변이 모눈종이 테두리 위에 있을까?
bool onBorder(long long x1, long long y1, long long x2, long long y2) {
    if (x1 == x2 && (x1 == 0 || x1 == W)) return true;
    if (y1 == y2 && (y1 == 0 || y1 == H)) return true;
    return false;
}

// 왼쪽 아래에서 시계 반대 방향으로 테두리를 따라 걸은 거리
long long walk(long long x, long long y) {
    if (y == 0) return x;                 // 아래쪽
    if (x == W) return W + y;             // 오른쪽
    if (y == H) return W + H + (W - x);   // 위쪽
    return 2 * W + H + (H - y);           // 왼쪽
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0);

    int n;
    cin >> W >> H >> n;
    vector<long long> x(n), y(n);
    for (int i = 0; i < n; i++) cin >> x[i] >> y[i];

    long long around = 2 * (W + H);   // 모눈종이 둘레
    long long polygon = 0;            // 다각형 둘레
    int start = -1;                   // 테두리 위에 있는 변 하나
    for (int i = 0; i < n; i++) {
        int j = (i + 1) % n;
        polygon += abs(x[i] - x[j]) + abs(y[i] - y[j]);
        if (onBorder(x[i], y[i], x[j], y[j])) start = j;
    }

    if (start == -1) {   // 테두리에 닿지 않으면 구멍 뚫린 조각 하나
        cout << 1 << " " << around + polygon << "\n";
        return 0;
    }

    int count = 0;
    long long best = 0;
    long long length = 0;   // 테두리를 떠난 뒤 걸은 거리
    int from = start;       // 테두리를 떠난 꼭짓점
    for (int k = 0; k < n; k++) {
        int i = (start + k) % n, j = (i + 1) % n;
        if (onBorder(x[i], y[i], x[j], y[j])) {
            if (length > 0) {   // 테두리로 돌아왔으니 조각 하나 완성
                long long side = walk(x[i], y[i]) - walk(x[from], y[from]);
                if (side < 0) side += around;
                count++;
                best = max(best, length + side);
            }
            length = 0;
            from = j;
        } else {
            length += abs(x[i] - x[j]) + abs(y[i] - y[j]);
        }
    }

    cout << count << " " << best << "\n";
    return 0;
}
