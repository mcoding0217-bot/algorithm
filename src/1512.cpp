#include <iostream>
#include <vector>
using namespace std;

int n, m, k, limitValue;
int board[301][301];
int rowOf[301];        // rowOf[c]: c열과 짝이 된 행
bool visitedCol[301], visitedRow[301];

// limitValue보다 큰 칸으로 r행의 짝이 될 열 찾기 (이분 매칭)
bool match(int r) {
    visitedRow[r] = true;
    for (int c = 1; c <= m; c++) {
        if (board[r][c] <= limitValue || visitedCol[c]) continue;
        visitedCol[c] = true;
        if (rowOf[c] == 0 || match(rowOf[c])) {
            rowOf[c] = r;
            return true;
        }
    }
    return false;
}

void clearVisited() {
    for (int i = 0; i <= 300; i++) visitedCol[i] = visitedRow[i] = false;
}

// value보다 큰 칸을 행과 열 k개 이하로 모두 가릴 수 있을까?
bool possible(int value) {
    limitValue = value;
    for (int c = 0; c <= 300; c++) rowOf[c] = 0;
    int pairs = 0;
    for (int r = 1; r <= n; r++) {
        clearVisited();
        if (match(r)) pairs++;
        if (pairs > k) return false;
    }
    return true;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin >> n >> m >> k;
    for (int r = 1; r <= n; r++)
        for (int c = 1; c <= m; c++) cin >> board[r][c];

    // 이분 탐색으로 가장 작은 답 찾기
    int low = 1, high = 500000;
    while (low < high) {
        int mid = (low + high) / 2;
        if (possible(mid)) high = mid;
        else low = mid + 1;
    }
    possible(low);   // 정답으로 짝을 다시 짓기

    // 짝이 없는 행에서 출발해 갈 수 있는 곳을 표시하기
    vector<bool> hasPair(n + 1, false);
    for (int c = 1; c <= m; c++) hasPair[rowOf[c]] = true;
    clearVisited();
    for (int r = 1; r <= n; r++)
        if (!hasPair[r] && !visitedRow[r]) match(r);

    // 가릴 줄: 표시 안 된 행 + 표시된 열
    vector<bool> pickRow(n + 1, false), pickCol(m + 1, false);
    int rows = 0, cols = 0;
    for (int r = 1; r <= n; r++)
        if (!visitedRow[r]) { pickRow[r] = true; rows++; }
    for (int c = 1; c <= m; c++)
        if (visitedCol[c]) { pickCol[c] = true; cols++; }

    // 꼭 k개를 골라야 하니까 모자라면 아무 행이나 더 고르기
    for (int r = 1; r <= n && rows + cols < k; r++)
        if (!pickRow[r]) { pickRow[r] = true; rows++; }

    cout << low << "\n" << rows;
    for (int r = 1; r <= n; r++) if (pickRow[r]) cout << " " << r;
    cout << "\n" << cols;
    for (int c = 1; c <= m; c++) if (pickCol[c]) cout << " " << c;
    cout << "\n";
    return 0;
}
