"""
입력: a와 b가 공백으로 구분됨, 몇 줄인지 알 수 없음
출력: a + b

1. 무한루프를 돌며 값을 받고 출력한다.
2. 값을 받지 않으면 종료한다.
"""

while True:
    try:
        a, b = map(int, input().split())
        print(a+b)
    except EOFError:
        break