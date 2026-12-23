def solution(nums):
    return min(len(nums)//2, len(set(nums)))

# 입력: list
# 출력: 최대로 다른 수의 개수

# set으로 중복을 없앤다.
# n/2와 len(set) 중 min을 고른다.