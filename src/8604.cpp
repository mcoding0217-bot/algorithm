#include <cstdio>
using namespace std;

int main() {
    int n;
    scanf("%d", &n);

    int now = 0;           // 지금 서 있는 곳
    int answer = 0;        // 이동 횟수
    for (int i = 0; i < n; i++) {
        int x;
        scanf("%d", &x);

        int gap = (x - 1) - now;          // 점프할 곳까지의 거리
        if (gap < 0) {                    // 장애물이 바로 붙어 있어요
            printf("-1\n");
            return 0;
        }
        answer += (gap + 1) / 2;          // 2칸씩 가고, 1칸 남으면 걸어요
        answer += 1;                      // 장애물 뛰어넘기
        now = x + 1;
    }

    printf("%d\n", answer);
    return 0;
}
