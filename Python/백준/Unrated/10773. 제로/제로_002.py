"""
입력: 정수 k, 그 다음 k번 동안 정수
출력: 최종 합

1. stack을 선언한다.
2. 정수 k를 입력받고 k번동안 for문을 돈다.
3. 입력받은 정수가 0이 아닐 때는 append를, 0일 때는 pop한다.
4. stack 값들의 합을 출력한다.
"""
st = list()
for _ in range(int(input())):
    num = int(input())
    if num != 0: st.append(num)
    else: st.pop()

print(sum(st))