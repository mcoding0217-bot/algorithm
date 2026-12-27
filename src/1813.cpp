#include <iostream>
#include <vector>
using namespace std;

// a * A + b * B + c > 0 이라는 뜻의 식
struct Rule { long long a, b, c; };

// 한 줄을 읽어 (왼쪽 추 - 오른쪽 추)로 정리하기
Rule readLine(char& sign) {
    Rule r = {0, 0, 0};
    int side = 1;                  // 왼쪽은 +1, 오른쪽은 -1
    char ch;
    while (cin >> ch && ch != '$') {
        if (ch == 'A') r.a += side;
        else if (ch == 'B') r.b += side;
        else if (ch == '1') r.c += side;
        else { sign = ch; side = -1; }   // <, >, | 를 만나면 오른쪽 시작
    }
    return r;
}

Rule flip(Rule r) {                // 양쪽 접시 바꾸기
    r.a = -r.a; r.b = -r.b; r.c = -r.c;
    return r;
}

// 모든 식을 한꺼번에 만족하는 A와 B가 있을까?
bool possible(const vector<Rule>& rules) {
    // 1. B 없애기: B가 +인 식과 -인 식을 짝지어 더하기
    vector<Rule> onlyA;
    for (size_t i = 0; i < rules.size(); i++) {
        if (rules[i].b == 0) onlyA.push_back(rules[i]);
        if (rules[i].b <= 0) continue;
        for (size_t j = 0; j < rules.size(); j++) {
            if (rules[j].b >= 0) continue;
            long long p = -rules[j].b, q = rules[i].b;
            Rule r = { rules[i].a * p + rules[j].a * q, 0,
                       rules[i].c * p + rules[j].c * q };
            onlyA.push_back(r);
        }
    }
    // 2. A 없애기: 남은 숫자가 0보다 크지 않으면 말이 안 돼요
    for (size_t i = 0; i < onlyA.size(); i++) {
        if (onlyA[i].a == 0 && onlyA[i].c <= 0) return false;
        if (onlyA[i].a <= 0) continue;
        for (size_t j = 0; j < onlyA.size(); j++) {
            if (onlyA[j].a >= 0) continue;
            long long p = -onlyA[j].a, q = onlyA[i].a;
            if (onlyA[i].c * p + onlyA[j].c * q <= 0) return false;
        }
    }
    return true;
}

int main() {
    int k;
    cin >> k;
    vector<Rule> rules;
    Rule plusA = {1, 0, 0}, plusB = {0, 1, 0};
    rules.push_back(plusA);        // 추의 무게는 0보다 커요
    rules.push_back(plusB);

    char sign = '>';
    for (int i = 0; i < k; i++) {
        Rule r = readLine(sign);
        rules.push_back(sign == '>' ? r : flip(r));
    }

    for (int i = 0; i < 5; i++) {
        Rule q = readLine(sign);
        rules.push_back(q);                  // 왼쪽이 무겁다고 해 보기
        bool leftOk = possible(rules);
        rules.back() = flip(q);              // 오른쪽이 무겁다고 해 보기
        bool rightOk = possible(rules);
        rules.pop_back();

        if (leftOk && !rightOk) cout << ">\n";
        else if (!leftOk && rightOk) cout << "<\n";
        else cout << "?\n";
    }
    return 0;
}
