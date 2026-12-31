"""
입력: a와 b가 공백으로 구분됨, 몇 줄인지 알 수 없음
출력: a + b - 4

1. ??? 함수로 line을 통째로 읽어와 for문을 돌린다.
2. 값을 출력한다.
"""
import sys
for line in sys.stdin.readlines():
    a, b = map(int, line.split())
    print(a+b)