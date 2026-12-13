# 방법 1
def solution(num, k):
    answer = 1
    for i,n in enumerate(str(num), start=1):
        if int(n) == k: return i
    return -1

# 방법 2
def solution (num, k):
    try:
        return str(num).index(str(k)) + 1
    except ValueError:
        return -1