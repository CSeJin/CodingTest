"""
입력: 최고점 k, 박스 당 사과 개수 m, 사과들의 점수 score
출력: 과일장수가 얻을 수 있는 최대 이익 sum(p*m*상자의 개수)

1. score를 정렬한다.
2. score에서 m개씩 pop하고, 마지막 사과에는 p를 할당해 최종 이익에 더한다.
3. while의 조건은 남은 score의 길이가 m보다 크거나 같을 때이다.
4. 전부 더해진 최종 이익을 반환한다.
"""
def solution(k, m, score):
    score.sort()
    profit = 0
    while len(score) >= m:
        for i in range(m-1):
            score.pop()
        p = score.pop()
        profit += p * m
    return profit