"""
입력: 0~9로 이루어진 배열
출력: 순서가 유지된 채 연속 중복이 제거된 배열
"""
def solution(arr):
    stack = []
    for x in arr:
        if not stack or stack[-1] != x:
            stack.append(x)
    return stack