#include <iostream>
using namespace std;

int main() {
    int best = 0;             // 지금까지 가장 큰 수 (자연수는 모두 0보다 커요)
    int bestRow = 0, bestCol = 0;   // 그 수가 있는 행과 열

    for (int row = 1; row <= 9; row++) {
        for (int col = 1; col <= 9; col++) {
            int x;
            cin >> x;
            if (x > best) {   // 더 큰 수가 나오면 1등 바꾸기
                best = x;
                bestRow = row;
                bestCol = col;
            }
        }
    }

    cout << best << "\n";
    cout << bestRow << " " << bestCol << "\n";
    return 0;
}
