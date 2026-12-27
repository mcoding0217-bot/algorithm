#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

struct Line { long long x1, y1, x2, y2; };

// 점 (px, py)가 선의 어느 쪽에 있을까? 양수: 왼쪽, 음수: 오른쪽, 0: 선 위
long long side(const Line& s, long long px, long long py) {
    return (s.x2 - s.x1) * (py - s.y1) - (s.y2 - s.y1) * (px - s.x1);
}

// 선분이 정사각형 안을 지나갈까?
bool passes(const Line& s) {
    // 선분 전체가 왼쪽, 오른쪽, 아래쪽, 위쪽 바깥에만 있으면 안 지나가요
    if (max(s.x1, s.x2) <= -10 || min(s.x1, s.x2) >= 10) return false;
    if (max(s.y1, s.y2) <= -10 || min(s.y1, s.y2) >= 10) return false;

    // 네 꼭짓점이 선의 양쪽으로 나뉘어야 지나가요
    long long c[4] = { side(s, 10, 10), side(s, 10, -10),
                       side(s, -10, -10), side(s, -10, 10) };
    bool leftSide = false, rightSide = false;
    for (int i = 0; i < 4; i++) {
        if (c[i] > 0) leftSide = true;
        if (c[i] < 0) rightSide = true;
    }
    return leftSide && rightSide;
}

// 두 선이 정사각형 안에서 만날까?
bool meetInside(const Line& p, const Line& q) {
    long long dx = p.x2 - p.x1, dy = p.y2 - p.y1;
    long long ex = q.x2 - q.x1, ey = q.y2 - q.y1;
    long long d = dx * ey - dy * ex;
    if (d == 0) return false;            // 나란하면 만나지 않아요
    long long t = (q.x1 - p.x1) * ey - (q.y1 - p.y1) * ex;

    // 만나는 점은 (X / d, Y / d). 나누지 않고 비교해서 오차가 없어요
    long long X = p.x1 * d + dx * t;
    long long Y = p.y1 * d + dy * t;
    if (d < 0) { d = -d; X = -X; Y = -Y; }
    return -10 * d < X && X < 10 * d && -10 * d < Y && Y < 10 * d;
}

int main() {
    int n;
    cin >> n;
    vector<Line> good;        // 정사각형을 지나가는 선분만 모으기
    int answer = 1;           // 처음에는 영역이 1개
    for (int i = 0; i < n; i++) {
        Line s;
        cin >> s.x1 >> s.y1 >> s.x2 >> s.y2;
        if (!passes(s)) continue;
        answer++;                                   // 선분 하나에 1개
        for (size_t j = 0; j < good.size(); j++)
            if (meetInside(good[j], s)) answer++;   // 만나는 점 하나에 1개
        good.push_back(s);
    }
    cout << answer << "\n";
    return 0;
}
