#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0);

    int n;
    cin >> n;
    vector<char> card(n);
    for (int i = 0; i < n; i++) cin >> card[i];

    int m, k;
    cin >> m >> k;
    vector<int> a(k), b(k);      // 길의 양 끝 마을
    vector<char> color(k);       // 길의 색깔
    for (int i = 0; i < k; i++) cin >> a[i] >> b[i] >> color[i];

    // now[v]: 지금 v번 마을에 있을 때의 최고 점수, -1은 올 수 없다는 뜻
    vector<int> now(m + 1, -1);
    now[1] = 0;                  // 1번 마을에서 0점으로 시작
    int answer = 0;

    for (int i = 0; i < n; i++) {            // 카드를 한 장씩 내기
        vector<int> next(m + 1, -1);
        for (int j = 0; j < k; j++) {        // 모든 길을 살펴보기
            int point = 0;
            if (card[i] == color[j]) point = 10;
            // 길은 양쪽으로 다닐 수 있어요
            if (now[a[j]] >= 0) next[b[j]] = max(next[b[j]], now[a[j]] + point);
            if (now[b[j]] >= 0) next[a[j]] = max(next[a[j]], now[b[j]] + point);
        }
        now = next;
        for (int v = 1; v <= m; v++) answer = max(answer, now[v]);
    }

    cout << answer << "\n";
    return 0;
}
