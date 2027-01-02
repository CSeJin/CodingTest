"""
입력: 3줄동안 자연수 a, b, c가 주어진다.
출력: 0~9가 a*b*c에 몇 번 나오는지 줄바꿈하며 출력한다.

1. a, b, c를 입력받아 곱한다.
2. 0~9를 키로 갖는 딕셔너리의 값을 모두 0으로 해 선언한다.
3. a*b*c를 문자로 바꿔 for문에 태운다.
4. for문 안에서 딕셔너리의 키에 해당하면 value를 +1한다.
5. 출력한다.
"""

num = 1
d = {str(i): 0 for i in range(10)}

for _ in range(3): num *= int(input())

for n in str(num): d[n] +=1

for v in d.values(): print(v)
