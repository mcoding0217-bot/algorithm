#include <iostream>
using namespace std;

int main() {
    int a, b;
    cin >> a >> b;
    int d = b - a;                       // 처음 점의 차이

    int g = d < 0 ? -d : d;
    while (g > 0 && g % 2 == 0) g /= 2;  // 홀수가 될 때까지 반으로 나누기

    for (int i = 0; i < 5; i++) {
        int p, q;
        cin >> p >> q;
        int e = q - p;                   // 물어본 점의 차이
        bool ok;
        if (d == 0) ok = (e == 0);                  // 차이가 0이면 계속 0
        else if (d > 0) ok = (e > 0 && e % g == 0); // 양수이고 g의 배수
        else ok = (e < 0 && e % g == 0);            // 음수이고 g의 배수
        cout << (ok ? "Y" : "N") << "\n";
    }
    return 0;
}
