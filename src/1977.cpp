#include <iostream>
#include <vector>
using namespace std;

typedef vector<int> State;   // 바구니 네 개에 든 계란 수

// x와 y에서 하나씩 꺼내 z에 두 개 담기
void work(State& s, int x, int y, int z) {
    s[x]--;
    s[y]--;
    s[z] += 2;
}

// t번 바구니에 모두 모으기. 지나온 상태를 path에 적고, 막히면 false
bool collect(State s, int t, vector<State>& path) {
    while (true) {
        // 나머지 세 바구니를 계란이 많은 순서 a, b, c로 정하기
        int o[3], k = 0;
        for (int i = 0; i < 4; i++) if (i != t) o[k++] = i;
        for (int i = 0; i < 2; i++)
            for (int j = 0; j < 2 - i; j++)
                if (s[o[j]] < s[o[j + 1]]) swap(o[j], o[j + 1]);
        int a = o[0], b = o[1], c = o[2];
        int rest = s[a] + s[b] + s[c];   // 아직 못 모은 계란
        if (rest == 0) return true;

        if (rest % 2 == 1 && s[t] > 0) work(s, t, a, c);   // 홀수면 짝수로 만들기
        else if (s[a] > s[b] + s[c]) {                     // a가 너무 많으면 나누기
            if (s[b] > 0) work(s, a, b, c);
            else if (s[t] > 0) work(s, t, a, b);
            else return false;
        }
        else if (s[b] > 0) work(s, a, b, t);               // 두 개씩 모으기
        else return false;
        path.push_back(s);
    }
}

int main() {
    int k;
    cin >> k;
    State start(4);
    for (int i = 0; i < 4; i++) cin >> start[i];

    vector<State> best;
    bool found = false;
    // 첫 작업을 모두 해 보고(x == y면 첫 작업 없이), 모을 바구니도 모두 해 보기
    for (int x = 0; x < 4; x++)
        for (int y = x; y < 4; y++)
            for (int z = 0; z < 4; z++) {
                State s = start;
                vector<State> first(1, start);
                if (x == y) {
                    if (x > 0 || z > 0) continue;   // 첫 작업 없이는 한 번만
                } else {
                    if (z == x || z == y || s[x] == 0 || s[y] == 0) continue;
                    work(s, x, y, z);
                    first.push_back(s);
                }
                for (int t = 0; t < 4; t++) {
                    vector<State> path = first;
                    if (!collect(s, t, path)) continue;
                    if (!found || path.size() < best.size()) {
                        best = path;
                        found = true;
                    }
                }
            }

    for (size_t i = 0; i < best.size(); i++)
        cout << best[i][0] << " " << best[i][1] << " "
             << best[i][2] << " " << best[i][3] << "\n";
    return 0;
}
