#include <cstdio>
#include <algorithm>
using namespace std;

struct Student { int x, s, id; };
Student st[500005];
int answer[500005];

bool byX(const Student &a, const Student &b) { return a.x < b.x; }
bool bySchool(const Student &a, const Student &b) {
    if (a.s != b.s) return a.s < b.s;
    return a.x < b.x;
}

// l번부터 r번 앞까지의 학생끼리, 거리 k 이하인 사람 수를 sign배로 더해요
void countNear(int l, int r, int k, int sign) {
    int left = l, right = l;
    for (int i = l; i < r; i++) {
        while (st[i].x - st[left].x > k) left++;
        while (right < r && st[right].x - st[i].x <= k) right++;
        answer[st[i].id] += sign * (right - left - 1);   // 나는 빼요
    }
}

// 입력이 아주 많아서 scanf보다 빠르게 읽어요
int readNum() {
    int c = getchar();
    while (c < '0') c = getchar();
    int v = 0;
    while (c >= '0') {
        v = v * 10 + (c - '0');
        c = getchar();
    }
    return v;
}

int main() {
    int n, k1, k2;
    n = readNum();
    k1 = readNum();
    k2 = readNum();
    for (int i = 0; i < n; i++) {
        st[i].x = readNum();
        st[i].s = readNum();
        st[i].id = i;
    }

    // 1. 학교를 따지지 않고 거리 K2 이하를 모두 세요
    sort(st, st + n, byX);
    countNear(0, n, k2, 1);

    // 2. 같은 학교끼리는 K2로 센 것을 빼고 K1으로 다시 세요
    sort(st, st + n, bySchool);
    for (int l = 0; l < n; ) {
        int r = l;
        while (r < n && st[r].s == st[l].s) r++;
        countNear(l, r, k2, -1);
        countNear(l, r, k1, 1);
        l = r;
    }

    for (int i = 0; i < n; i++) printf("%d ", answer[i]);
    printf("\n");
    return 0;
}
