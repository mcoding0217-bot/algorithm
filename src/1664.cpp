#include <iostream>
#include <vector>
using namespace std;

const long long MOD = 42043;
int n, k, t;

// 두 표를 합치기: 합이 i인 경우와 합이 j인 경우를 이으면 합은 i + j
vector<long long> join(const vector<long long>& a, const vector<long long>& b) {
    vector<long long> c(k + 1, 0);
    for (int i = 0; i <= k; i++) {
        if (a[i] == 0) continue;
        for (int j = 0; i + j <= k; j++) {   // 합이 k를 넘으면 지니까 세지 않기
            c[i + j] += a[i] * b[j];
        }
    }
    for (int i = 0; i <= k; i++) c[i] %= MOD;
    return c;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0);

    cin >> n >> k >> t;   // n: 돌리는 횟수, k: 조약돌 수, t: 숫자 개수

    vector<long long> power(k + 1, 0);    // 처음에는 1번 돌린 표
    for (int i = 0; i < t; i++) {
        int x;
        cin >> x;
        if (x <= k) power[x]++;
    }

    vector<long long> result(k + 1, 0);   // 처음에는 0번 돌린 표
    result[0] = 1;                        // 안 돌리면 합이 0인 경우 1가지

    while (n > 0) {
        if (n % 2 == 1) result = join(result, power);   // 홀수면 답에 합치기
        n /= 2;
        if (n > 0) power = join(power, power);          // 1번, 2번, 4번, 8번...
    }

    long long answer = 0;
    for (int i = 0; i <= k; i++) answer += result[i];   // 합이 k 이하인 경우 모두 더하기
    cout << answer % MOD << endl;
    return 0;
}
