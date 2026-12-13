def solution(num, k):
    answer = 1
    for i,n in enumerate(str(num), start=1):
        if int(n) == k: return i
    return -1