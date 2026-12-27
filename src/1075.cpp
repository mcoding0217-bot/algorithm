#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> w(n);
    for (int i = 0; i < n; i++) cin >> w[i];

    vector<int> s = w;             // 정리가 끝난 모습
    sort(s.begin(), s.end());
    int lightest = s[0];           // 전체에서 가장 가벼운 짐

    vector<bool> done(n, false);
    long long answer = 0;
    for (int i = 0; i < n; i++) {
        if (done[i]) continue;

        // i번 칸에서 시작해 고리 하나를 따라가기
        long long sum = 0;         // 고리에 있는 짐 무게의 합
        long long len = 0;         // 고리에 있는 짐의 수
        long long small = w[i];    // 고리에서 가장 가벼운 짐
        int p = i;
        while (!done[p]) {
            done[p] = true;
            sum += w[p];
            len++;
            small = min(small, (long long)w[p]);
            // 이 짐이 가야 할 칸으로 이동
            p = lower_bound(s.begin(), s.end(), w[p]) - s.begin();
        }
        if (len == 1) continue;    // 이미 제자리

        // 방법 1: 고리에서 가장 가벼운 짐으로 정리하기
        long long way1 = sum + (len - 2) * small;
        // 방법 2: 전체에서 가장 가벼운 짐을 잠깐 빌려 오기
        long long way2 = sum + small + (len + 1) * lightest;
        answer += min(way1, way2);
    }

    cout << answer << "\n";
    return 0;
}
