#include <cstdio>
#include <vector>
using namespace std;

int next_[200005];              // 다음에 갈 정점

struct Train { int head, tail; };   // 이어진 길 한 줄의 처음과 끝

int main() {
    int n;
    scanf("%d", &n);

    vector<Train> st;               // 맨 아래 줄은 언제나 1로 시작해요
    st.push_back({1, 1});
    long long before;
    scanf("%lld", &before);

    for (int v = 2; v <= n; v++) {
        long long c = 1;            // 마지막 정점 다음은 줄이 하나예요
        if (v < n) scanf("%lld", &c);

        if (c > before) {
            st.push_back({v, v});           // 새 줄 만들기
        } else if (c == before) {
            next_[st.back().tail] = v;      // 맨 위 줄 끝에 붙이기
            st.back().tail = v;
        } else {
            Train b = st.back();            // 두 줄을 v로 잇기
            st.pop_back();
            next_[st.back().tail] = v;
            next_[v] = b.head;
            st.back().tail = b.tail;
        }
        before = c;
    }

    for (int v = 1; v != 0; v = next_[v]) printf("%d ", v);
    printf("\n");
    return 0;
}
