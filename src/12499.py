n = int(input())
a = input()

prey = {"R": "S", "S": "P", "P": "R"}       # 내가 이기는 카드
enemy = {"R": "P", "S": "R", "P": "S"}      # 나를 이기는 카드

left = {"R": 0, "S": 0, "P": 0}             # 내 왼쪽에 있는 카드 개수
right = {"R": 0, "S": 0, "P": 0}            # 내 오른쪽에 있는 카드 개수
for me in a:
    right[me] += 1

answer = []
for me in a:
    right[me] -= 1              # 나는 오른쪽에서 빠져요

    # 천적이 없거나, 천적을 잡아 줄 카드가 있으면 안전해요
    left_ok = left[enemy[me]] == 0 or left[prey[me]] > 0
    right_ok = right[enemy[me]] == 0 or right[prey[me]] > 0
    answer.append("1" if left_ok and right_ok else "0")

    left[me] += 1               # 이제 나는 다음 사람의 왼쪽이에요

print("".join(answer))
#! left, right :: 내 왼쪽과 오른쪽에 있는 카드의 수를 세는 딕셔너리예요.
#! prey, enemy :: 내가 이기는 카드와 나를 이기는 카드예요.
#! "".join(answer) :: 글자들을 빈칸 없이 이어 붙여요.
