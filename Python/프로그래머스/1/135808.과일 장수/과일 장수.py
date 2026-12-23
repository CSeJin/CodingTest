def solution(k, m, score):
    profit = 0
    score.sort()
    while len(score) >= m:
        box = [score.pop() for _ in range(m)]
        profit += box[-1]*m
    return profit
    
# 입력: 박스 당 사과 개수 m개, 최고점 k, 사과 점수 리스트
# 출력: m개 숫자를 선택해 최저사과점수p*m*상자개수 =최대이익
