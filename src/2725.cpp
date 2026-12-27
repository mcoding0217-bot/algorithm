#include <iostream>
using namespace std;

int main() {
    long long n, m, now;
    cin >> n >> m;      // n: 한 바퀴 칸 수, m: 목표 개수
    cin >> now;         // 지금 위치

    long long bestSize = n;   // 지금까지 가장 작은 힘의 크기
    long long answer = 0;     // 그때의 답 (+ 또는 -)

    for (int i = 0; i < m; i++) {
        long long target;
        cin >> target;

        // 시계방향으로 갈 때와 반시계방향으로 갈 때의 칸 수
        long long go = ((target - now) % n + n) % n;
        long long back = n - go;

        // 둘 중 가까운 쪽 고르기 (같으면 시계방향)
        long long size, move;
        if (go <= back) {
            size = go;
            move = go;
        } else {
            size = back;
            move = -back;
        }

        // 더 작으면 바꾸기, 크기가 같으면 양수로 바꾸기
        if (size < bestSize || (size == bestSize && move > 0)) {
            bestSize = size;
            answer = move;
        }
    }

    cout << answer << endl;
    return 0;
}
