"""
입력: 회원의 수 n, n개의 가입순 나이 이름
출력: '나이 이름'으로 나이 오름차순, 가입순서 오름차순으로 출력

1. for문을 돌며 리스트에 멤버정보를 추가한다.
2. ls의 각 멤버 정보 앞쪽을 분리해 정렬한다.
"""

n = int(input())
ls = [input() for _ in range(n)]
ls.sort(key = lambda x: int(x.split()[0]))

for member in ls: print(member)