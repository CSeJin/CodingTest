"""
입력
- 학생 수 num
- 앞서갈 리스트 lst
출력: 최종적으로 줄을 선 순서를 공백으로 구분해 출력

1. num만큼의 리스트 students를 생성한다.
2. students로 for문을 돌며 자리를 바꾼다.
    1) insert를 사용한다.
    2) insert를 직접 구현한다.
        - i번째를 temp 변수에 넣어놓는다.
        - lst로 for문을 돌며 이전 숫자들을 하나씩 오른쪽, 그러니까 기존 인덱스+1자리에 할당한다.
        - 마지막에 temp에 넣어놓은 i를 넣는다.
3. 출력한다.
"""

num = int(input())
lst = list(map(int, input().split()))
students = []

for i in range(num):
    students.append(i+1)
    tmp = students[i]
    for j in range(i, i-lst[i], -1):
        students[j] = students[j-1]
    students[i-lst[i]] = tmp

print(*students)