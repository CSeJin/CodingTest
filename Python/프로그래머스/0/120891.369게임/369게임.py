# 방법 1
def solution(order):
    answer = 0
    num = list(str(order))
    for s in num:
        if int(s) == 0: continue
        if int(s)%3==0: answer +=1
    return answer

# 방법 2
def solution(order):
    order = str(order)
    return order.count('3') + order.count('6') + order.count('9')