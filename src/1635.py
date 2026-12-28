import sys
data = sys.stdin.read().split()

n = int(data[0])
L = int(data[1])
word = data[2:2 + n]
memo = {}           # 한 번 구한 답을 적는 메모장

# remain: 더 채워야 할 글자 수
# rest: 아직 짝을 못 찾은 글자들
# where: rest가 있는 쪽 (0은 왼쪽, 1은 오른쪽)
def solve(remain, rest, where):
    if remain == 0:             # 다 채웠으면 남은 글자가 팰린드롬인지 확인
        return 1 if rest == rest[::-1] else 0
    if rest == "":              # 짝을 다 찾았으면 왼쪽에 새 단어 붙이기
        where = 1

    key = (remain, rest, where)
    if key in memo:
        return memo[key]

    total = 0
    r = len(rest)
    for w in word:
        size = len(w)
        if size > remain:
            continue
        m = min(r, size)        # 짝을 맞춰 볼 글자 수
        back = w[::-1]          # 거꾸로 뒤집은 단어
        if where == 0:          # 왼쪽에 남았으니 오른쪽에 붙이기
            if rest[:m] != back[:m]:
                continue
            if r > size:
                total += solve(remain - size, rest[m:], 0)
            else:
                total += solve(remain - size, w[:size - m], 1)
        else:                   # 오른쪽에 남았으니 왼쪽에 붙이기
            if rest[r - m:] != back[size - m:]:
                continue
            if r > size:
                total += solve(remain - size, rest[:r - m], 1)
            else:
                total += solve(remain - size, w[m:], 0)

    memo[key] = total
    return total

print(solve(L, "", 1))
#! solve(…) :: 남은 자리를 채워서 팰린드롬을 만드는 방법 수예요.
#! memo :: 한 번 구한 답을 적어 두는 딕셔너리예요.
#! w[::-1] :: 단어를 거꾸로 뒤집어요. 그래서 짝을 한 번에 비교할 수 있어요.
