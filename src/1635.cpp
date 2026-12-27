#include <iostream>
#include <string>
#include <vector>
#include <map>
#include <algorithm>
using namespace std;

int n, L;
vector<string> word;
map<pair<int, string>, long long> memo[2];   // 한 번 구한 답을 적는 메모장

// remain: 더 채워야 할 글자 수
// rest: 아직 짝을 못 찾은 글자들
// where: rest가 있는 쪽 (0은 왼쪽, 1은 오른쪽)
long long solve(int remain, string rest, int where) {
    if (remain == 0) {   // 다 채웠으면 남은 글자가 팰린드롬인지 확인
        string r(rest.rbegin(), rest.rend());
        return r == rest ? 1 : 0;
    }
    if (rest.empty()) where = 1;   // 짝을 다 찾았으면 왼쪽에 새 단어 붙이기

    pair<int, string> key(remain, rest);
    if (memo[where].count(key)) return memo[where][key];

    long long total = 0;
    int r = rest.size();
    for (int i = 0; i < n; i++) {
        const string& w = word[i];
        int len = w.size();
        if (len > remain) continue;
        int m = min(r, len);       // 짝을 맞춰 볼 글자 수
        bool ok = true;
        if (where == 0) {          // 왼쪽에 남았으니 오른쪽에 붙이기
            for (int j = 0; j < m; j++)
                if (rest[j] != w[len - 1 - j]) ok = false;
            if (!ok) continue;
            if (r > len) total += solve(remain - len, rest.substr(m), 0);
            else total += solve(remain - len, w.substr(0, len - m), 1);
        } else {                   // 오른쪽에 남았으니 왼쪽에 붙이기
            for (int j = 0; j < m; j++)
                if (rest[r - 1 - j] != w[j]) ok = false;
            if (!ok) continue;
            if (r > len) total += solve(remain - len, rest.substr(0, r - m), 1);
            else total += solve(remain - len, w.substr(m), 0);
        }
    }
    return memo[where][key] = total;
}

int main() {
    cin >> n >> L;
    word.resize(n);
    for (int i = 0; i < n; i++) cin >> word[i];
    cout << solve(L, "", 1) << "\n";
    return 0;
}
