#include <iostream>
#include <algorithm>
using namespace std;

int a[105], b[105];

int main() {
    int n, k;
    cin >> n >> k;
    for (int i = 1; i <= n; i++) cin >> a[i];

    // 맨 뒤 학생은 갈 수 있는 가장 오른쪽에 서요
    b[n] = a[n];

    // 뒤에서 앞으로 오면서 자리를 정해요
    for (int i = n - 1; i >= 1; i--) {
        b[i] = min(a[i], b[i + 1] - k);
    }

    for (int i = 1; i <= n; i++) cout << b[i] << " ";
    cout << "\n";
    return 0;
}
