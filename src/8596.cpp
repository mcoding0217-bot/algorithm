#include <cstdio>
#include <vector>
using namespace std;

typedef long long ll;
const ll MOD = 1000000007;

int main() {
    int t;
    scanf("%d", &t);
    while (t--) {
        int n;
        scanf("%d", &n);
        vector<bool> man(2 * n + 1, false);
        for (int i = 0; i < n; i++) {
            int l, r;
            scanf("%d %d", &l, &r);
            man[l] = true;
        }

        // st의 한 칸 = 아직 안 닫힌 커플. 표[a] = 바깥 커플이 a쌍일 때
        // 안쪽 커플들의 계산 결과를 모두 곱한 값
        vector<vector<int> > st;
        st.push_back(vector<int>(1, 1));       // 맨 바깥
        for (int i = 1; i <= 2 * n; i++) {
            if (man[i]) {
                st.push_back(vector<int>(st.size() + 1, 1));
                continue;
            }
            vector<int> in = st.back();        // 이 커플의 안쪽
            st.pop_back();
            vector<int> &out = st.back();
            for (int a = 0; a < (int)out.size(); a++) {
                // 새 짝 찾기: a+1명 중에서 골라요
                // 옛 짝을 다시 만난 경우는 빼요
                ll f = (ll)(a + 1) * in[a + 1] - in[a];
                f = (f % MOD + MOD) % MOD;
                out[a] = out[a] * f % MOD;
            }
        }
        printf("%d\n", st[0][0]);
    }
    return 0;
}
