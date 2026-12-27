#include <cstdio>
using namespace std;

int first_[300005], last_[300005];   // 각 수가 처음, 마지막으로 나온 자리

int main() {
    int n;
    scanf("%d", &n);
    for (int i = 1; i <= n; i++) {
        int x;
        scanf("%d", &x);
        if (first_[x] == 0) first_[x] = i;
        last_[x] = i;
    }

    int answer = 0;
    int before = 0;                       // 바로 앞의 작은 수
    for (int v = 1; v <= n; v++) {
        if (first_[v] == 0) continue;     // 나오지 않은 수
        // 작은 수의 마지막이 큰 수의 처음보다 뒤면 섞여 있어요
        if (before != 0 && last_[before] > first_[v]) answer++;
        before = v;
    }

    printf("%d\n", answer);
    return 0;
}
