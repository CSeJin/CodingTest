"""
입력:
- 포켓몬 개수 n과 맞춰야 하는 개수 m
- n번동안 1~n번에 해당하는 포켓몬 이름 입력
- m번동안 문제 입력

출력: 문제에 대한 답. 숫자가 들어오면 이름을, 이름이 들어오면 숫자를 반환한다.

1. n,m을 입력받는다.
2. n번동안 번호:이름 딕셔너리를 생성한다. 이때 이름:번호 딕셔너리도 함께 생성한다.
3. m번동안 문제를 받아 유형에 맞는 딕셔너리로 답변을 출력한다.
"""

n, m = map(int, input().split())
num_name, name_num = dict(), dict()

for idx in range(1, n+1):
    name = input()
    num_name[idx] = name
    name_num[name] = idx

for _ in range(m):
    question = input()
    if question.isdigit():
        print(num_name[int(question)])
    else:
        print(name_num[question])