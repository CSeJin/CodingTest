"""
입력: 0~9로 이루어진 배열
출력: 순서가 유지된 채 연속 중복이 제거된 배열
"""
def solution(arr):
    answer = []
    for i in range(len(arr)-1):
        if arr[i] != arr[i+1]: answer.append(arr[i])
    answer.append(arr[-1])
    return answer