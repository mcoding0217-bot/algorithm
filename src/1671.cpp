#include <iostream>
using namespace std;

bool black[102][102];   // 바깥 테두리까지 한 줄씩 넉넉하게

int main() {
    int n;
    cin >> n;
    for (int i = 0; i < n; i++) {
        int x, y;
        cin >> x >> y;
        // 번호를 1칸 밀어서, 0번과 101번 줄은 언제나 흰 칸으로 남겨요
        for (int a = x + 1; a <= x + 10; a++)
            for (int b = y + 1; b <= y + 10; b++)
                black[b][a] = true;
    }

    int answer = 0;
    for (int y = 1; y <= 100; y++) {
        for (int x = 1; x <= 100; x++) {
            if (!black[y][x]) continue;
            // 검은 칸의 네 이웃 중 흰 칸이 있는 쪽이 둘레예요
            if (!black[y + 1][x]) answer++;   // 위
            if (!black[y - 1][x]) answer++;   // 아래
            if (!black[y][x - 1]) answer++;   // 왼쪽
            if (!black[y][x + 1]) answer++;   // 오른쪽
        }
    }

    cout << answer << "\n";
    return 0;
}
