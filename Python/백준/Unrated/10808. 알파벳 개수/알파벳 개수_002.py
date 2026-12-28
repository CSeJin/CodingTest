"""
입력: 알파벳 소문자로 이루어진 단어 S
출력: 각 알파벳 별 포함 횟수를 공백으로 구분해 출력

1. 입력을 받는다.
2. 26개의 0으로 채워진 딕셔너리를 생성한다.
3. for문으로 단어를 돌리며 해당 key의 value += 1을 한다.
4. for문으로 출력한다.
"""

from string import ascii_lowercase
s = input()
dic = {}
for alphabet in ascii_lowercase: dic[alphabet] = 0

for alpha in s:
    dic[alpha] += 1

for a in dic.values(): print(a, end=" ")