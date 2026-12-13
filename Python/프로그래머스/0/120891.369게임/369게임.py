def solution(order):
    answer = 0
    num = list(str(order))
    for s in num:
        if int(s) == 0: continue
        if int(s)%3==0: answer +=1
    return answer