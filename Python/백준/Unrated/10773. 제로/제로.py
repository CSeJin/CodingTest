"""
입력:
- 입력받을 횟수 k
- k줄동안 정수가 주어짐

출력: 남아있는 모든 수의 합

1. 횟수 k를 입력받아 k번 동안 for문을 돈다.
2. 정수가 0이면 최근에 받은 수를 지우고, 아니라면 추가한다.
3. 리스트의 합을 구한다.
"""

k = int(input())
ls = list()
for i in range(k):
    num = int(input())
    if i == 0 and num == 0: continue
    ls.append(num) if num != 0 else ls.pop()

answer = 0

for i in ls:
    answer += i
print(answer)