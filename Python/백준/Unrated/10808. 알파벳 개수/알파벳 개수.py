word = input()
alphabet={}
from string import ascii_lowercase
for alpha in ascii_lowercase:
    alphabet[alpha]=0
for w in word:
    alphabet[w] += 1

for a in alphabet.values():
    print(a, end=" ")