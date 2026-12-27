#include <iostream>
#include <algorithm>
using namespace std;

int n, best;
int board[10][10];
bool used[20];      // ↙ 대각선에 비숍이 이미 있으면 true

// line번 ↘ 대각선에 비숍을 놓아 보기. count는 지금까지 놓은 수
void solve(int line, int count) {
    if (line > 2 * n - 2) {              // 마지막 대각선까지 다 봤어요
        best = max(best, count);
        return;
    }
    // 남은 대각선마다 하나씩 다 놓아도 1등을 못 이기면 그만 (가지치기)
    int left = (2 * n - 2 - line) / 2 + 1;
    if (count + left <= best) return;

    // ↘ 대각선에서는 (열 - 행)이 모두 같아요: line - (n - 1)
    for (int r = 0; r < n; r++) {
        int c = r + line - (n - 1);
        if (c < 0 || c >= n) continue;
        if (board[r][c] == 0 || used[r + c]) continue;
        used[r + c] = true;              // 놓기
        solve(line + 2, count + 1);
        used[r + c] = false;             // 되돌리기
    }
    solve(line + 2, count);              // 이 대각선에는 안 놓기
}

int main() {
    cin >> n;
    for (int r = 0; r < n; r++)
        for (int c = 0; c < n; c++) cin >> board[r][c];

    int answer = 0;
    for (int color = 0; color < 2; color++) {   // 검은 칸과 흰 칸을 따로 풀기
        best = 0;
        solve(color, 0);
        answer += best;
    }
    cout << answer << "\n";
    return 0;
}
