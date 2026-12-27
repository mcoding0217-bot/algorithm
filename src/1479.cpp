#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

const int MOD = 20070713;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0);

    int n;
    cin >> n;
    vector<pair<int, int> > robot(n);   // (오른쪽 끝, 왼쪽 끝)
    for (int i = 0; i < n; i++) cin >> robot[i].second >> robot[i].first;
    sort(robot.begin(), robot.end());   // 오른쪽 끝이 빠른 순서로

    vector<int> right(n);
    for (int i = 0; i < n; i++) right[i] = robot[i].first;

    // dp[i]: 앞의 로봇 i개 중에서, 서로 겹치지 않게 장치를 안 붙일 로봇을 고르는 방법 수
    vector<int> dp(n + 1);
    dp[0] = 1;                          // 아무도 안 고르는 방법 1가지
    for (int i = 1; i <= n; i++) {
        int left = robot[i - 1].second;
        // 오른쪽 끝이 left보다 앞에 있는 로봇의 수 (이분 탐색)
        int p = lower_bound(right.begin(), right.end(), left) - right.begin();
        dp[i] = (dp[i - 1] + dp[p]) % MOD;   // 안 고르기 + 고르기
    }

    cout << dp[n] << "\n";
    return 0;
}
