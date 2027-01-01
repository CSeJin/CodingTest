"""
입력:
- 도감에 수록되어있는 포켓몬 수 n, 맞춰야 하는 문제 수 m
- n번동안 포켓몬번호 1~n에 해당하는 이름이 입력으로 들어온다. 이때 첫글자 또는 마지막글자가 대문자이다.
- m번동안 문제가 입력된다.
출력:
- 알파벳 입력은 숫자를, 숫자 입력은 알파벳을 반환한다.

1. n, m을 입력받는다.
2. n번동안 for문을 돌며 dictionary를 구성한다. 이때 번호-이름 / 이름-번호 2개로 구성한다.
3. m번동안 for문을 돌며 매치되는 입력에 맞는 딕셔너리를 이용해 value를 출력한다.
"""

n, m = map(int, input().split())
kv, vk = dict(), dict()

for idx in range(1, n+1):
    name = input()
    kv[idx] = name
    vk[name] = idx

for _ in range(m):
    ques = input()
    if ques.isdigit():
        print(kv[int(ques)])
    else:
        print(vk[ques])