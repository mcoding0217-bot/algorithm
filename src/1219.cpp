#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    int rows, cols, paper, n;
    cin >> rows >> cols >> paper >> n;

    vector<int> col(n);      // 잘못 칠해진 칸의 열 번호
    int tallest = 1;         // 가장 높은 곳의 행 번호
    for (int i = 0; i < n; i++) {
        int r;
        cin >> r >> col[i];
        tallest = max(tallest, r);
    }
    sort(col.begin(), col.end());

    // 밑변에 맞춰 붙이니까 색종이는 적어도 tallest만큼 커야 해요
    int low = tallest, high = max(rows, cols);
    while (low < high) {
        int size = (low + high) / 2;

        // 크기가 size일 때 필요한 색종이 수 세기
        int used = 0;
        long long covered = 0;   // 여기까지 가렸어요
        for (int i = 0; i < n; i++) {
            if (col[i] > covered) {          // 아직 안 가려진 칸
                used++;                      // 이 칸부터 새 색종이 붙이기
                covered = (long long)col[i] + size - 1;
            }
        }

        if (used <= paper) high = size;      // 되면 더 작게
        else low = size + 1;                 // 안 되면 더 크게
    }

    cout << low << "\n";
    return 0;
}
