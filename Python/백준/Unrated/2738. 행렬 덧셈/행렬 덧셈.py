"""
입력:
- 행렬의 크기 n과 m
- 2n번동안 행렬의 행 원소 m개씩 (a, b)
출력:
- 행렬 a + b, 각 원소는 공백으로 구분, 행은 줄바꿈으로 구분

1. n과 m을 입력받는다.
2. 행렬 a와 b를 list로 선언한다.
3. n번동안 input을 받아 split()으로 list화, a의 원소로 저장한다.
4. n번동안 input을 받아 split()으로 list화, b의 원소로 저장한다.
5. n번동안 for문을 돌며 a의 원소와 b의 원소를 더하고 바로 출력한다.
"""

n, m = map(int, input().split())
a, b, = [], []

for _ in range(n): a.append(input().split())
for _ in range(n): b.append(input().split())

for i in range(n):
    answer = []
    for j in range(m):
        answer.append(int(a[i][j]) + int(b[i][j]))
    print(*answer)
