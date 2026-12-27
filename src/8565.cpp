#include <iostream>
#include <algorithm>
using namespace std;

int first_[2005];    // first_[x] = 카드 x를 처음 본 자리 (0이면 아직 못 봄)

int main() {
    int n;
    cin >> n;

    int answer = 0;
    for (int i = 1; i <= 2 * n; i++) {
        int x;
        cin >> x;
        if (first_[x] == 0) {
            first_[x] = i;                         // 처음 본 카드: 자리를 적어요
        } else {
            int between = i - first_[x] - 1;       // 두 번째 카드: 사이의 수를 세요
            answer = max(answer, between);
        }
    }

    cout << answer << "\n";
    return 0;
}
