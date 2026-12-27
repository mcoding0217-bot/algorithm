#include <iostream>
#include <vector>
using namespace std;

int n, m;
bool wall[102][102];
int down[102][102];     // 이 칸이 속한 ↘ 대각선 길의 번호
int up[102][102];       // 이 칸이 속한 ↙ 대각선 길의 번호
vector<int> go[10001];  // go[a]: ↘ 길 a와 만나는 ↙ 길들
int owner[10001];       // owner[b]: ↙ 길 b와 짝이 된 ↘ 길
int visited[10001];

// ↘ 길 a의 짝을 찾기 (이분 매칭)
bool match(int a, int turn) {
    for (size_t i = 0; i < go[a].size(); i++) {
        int b = go[a][i];
        if (visited[b] == turn) continue;
        visited[b] = turn;
        // 짝이 없거나, 지금 짝이 다른 길로 옮겨 갈 수 있으면 성공
        if (owner[b] == 0 || match(owner[b], turn)) {
            owner[b] = a;
            return true;
        }
    }
    return false;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n >> m;
    for (int i = 0; i < m; i++) {
        int r, c;
        cin >> r >> c;
        wall[r][c] = true;
    }

    int downCount = 0, upCount = 0;
    for (int r = 1; r <= n; r++) {
        for (int c = 1; c <= n; c++) {
            if (wall[r][c]) continue;
            // 바로 앞 대각선 칸에서 이어지면 같은 번호, 끊기면 새 번호
            if (down[r - 1][c - 1]) down[r][c] = down[r - 1][c - 1];
            else down[r][c] = ++downCount;
            if (up[r - 1][c + 1]) up[r][c] = up[r - 1][c + 1];
            else up[r][c] = ++upCount;
            go[down[r][c]].push_back(up[r][c]);   // 칸 하나가 두 길을 이어 줘요
        }
    }

    int answer = 0;
    for (int a = 1; a <= downCount; a++)
        if (match(a, a)) answer++;
    cout << answer << "\n";
    return 0;
}
