#include <iostream>
#include <algorithm>
using namespace std;

int black[101][101];    // 검은 칸이면 1
int height[101][101];   // 이 칸부터 아래로 이어진 검은 칸 수

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        int x, y;
        cin >> x >> y;
        // 색종이 한 장은 가로 10칸, 세로 10칸
        for (int a = x; a < x + 10; a++)
            for (int b = y; b < y + 10; b++)
                black[b][a] = 1;
    }

    int best = 0;
    for (int y = 0; y < 100; y++) {
        // 1. 높이 구하기: 검은 칸이면 바로 아래 칸의 높이 + 1
        for (int x = 0; x < 100; x++) {
            if (black[y][x] == 0) height[y][x] = 0;
            else if (y == 0) height[y][x] = 1;
            else height[y][x] = height[y - 1][x] + 1;
        }
        // 2. 왼쪽 끝을 정하고 오른쪽으로 한 칸씩 넓히기
        for (int left = 0; left < 100; left++) {
            int low = 100;   // 지금까지 가장 낮은 높이
            for (int right = left; right < 100; right++) {
                low = min(low, height[y][right]);
                if (low == 0) break;   // 흰 칸을 만나면 멈추기
                best = max(best, low * (right - left + 1));
            }
        }
    }

    cout << best << "\n";
    return 0;
}
