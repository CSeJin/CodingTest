"""
입력: tc 개수 t, t개의 줄동안 알파벳 대문자 문자열 s
출력: 각 tc 별 isPalindrome의 반환값과 recursion 함수의 호출 횟수를 한 줄에 공백으로 구분해 출력

1. t를 받고 t번동안 for문을 돌린다.
2. for문 안에 변수 count를 두고, 함수 recursion과 isPalindrome 안에서 부를 때마다 +1한다.
3. for문 안에서는 각 s를 입력받아 isPalindrome에 넣고, 그 값과 count를 출력한다.
"""


def recursion(s, left, right):
    if left >= right: return 1
    elif s[left] != s[right]: return 0
    else:
        global count
        count += 1
        return recursion(s, left+1, right -1)

def isPalindrome(s):
    global count
    count += 1
    return recursion(s, 0, len(s)-1)

t = int(input())
for i in range(t):
    count = 0
    string = input()
    print(isPalindrome(string), count)