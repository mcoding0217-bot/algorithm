#include <iostream>
#include <string>
using namespace std;

int cntL[128], cntR[128];   // 내 왼쪽, 오른쪽에 있는 카드 개수

int main() {
    int n;
    string a;
    cin >> n >> a;

    for (char c : a) cntR[(int)c]++;

    string answer;
    for (char me : a) {
        cntR[(int)me]--;            // 나는 오른쪽에서 빠져요

        char prey, enemy;           // 내가 이기는 카드, 나를 이기는 카드
        if (me == 'R')      { prey = 'S'; enemy = 'P'; }
        else if (me == 'S') { prey = 'P'; enemy = 'R'; }
        else                { prey = 'R'; enemy = 'S'; }

        // 천적이 없거나, 천적을 잡아 줄 카드가 있으면 안전해요
        bool leftOK  = cntL[(int)enemy] == 0 || cntL[(int)prey] > 0;
        bool rightOK = cntR[(int)enemy] == 0 || cntR[(int)prey] > 0;
        answer += (leftOK && rightOK) ? '1' : '0';

        cntL[(int)me]++;            // 이제 나는 다음 사람의 왼쪽이에요
    }

    cout << answer << "\n";
    return 0;
}
