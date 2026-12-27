#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0);

    int n;
    cin >> n;
    vector<pair<int, int> > wire(n);   // (A 위치, B 위치)
    for (int i = 0; i < n; i++) cin >> wire[i].first >> wire[i].second;
    sort(wire.begin(), wire.end());    // A 위치 순서로 줄 세우기

    vector<int> last;        // last[k]: 길이 k + 1인 줄의 가장 작은 끝 번호
    vector<int> place(n);    // 각 전깃줄이 몇 번째 자리에 들어갔는지
    for (int i = 0; i < n; i++) {
        int b = wire[i].second;
        // b보다 크거나 같은 첫 자리를 빨리 찾기 (이분 탐색)
        int p = lower_bound(last.begin(), last.end(), b) - last.begin();
        if (p == (int)last.size()) last.push_back(b);   // 맨 뒤에 붙이기
        else last[p] = b;                               // 더 작은 번호로 바꾸기
        place[i] = p;
    }

    // 뒤에서부터 거꾸로 보며 남길 전깃줄 고르기
    vector<bool> keep(n, false);
    int need = (int)last.size() - 1;
    for (int i = n - 1; i >= 0; i--) {
        if (place[i] == need) {
            keep[i] = true;
            need--;
        }
    }

    cout << n - last.size() << "\n";
    for (int i = 0; i < n; i++)
        if (!keep[i]) cout << wire[i].first << "\n";
    return 0;
}
