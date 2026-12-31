"""
입력: 단어의 개수 n, n번동안 알파벳 소문자로 이루어진 단어 word
출력: 길이가 짧은 것부터, 같다면 사전 순으로 정렬된 단어 출력

1. n을 입력받아 n번동안 for문을 돌며 word를 하나씩 받아 리스트에 저장한다.
2. lambda로 정렬한다.
"""
n = int(input())
ls = list(set(input() for _ in range(n)))

ls.sort(key = lambda x:(len(x), x))
for word in ls: print(word)
