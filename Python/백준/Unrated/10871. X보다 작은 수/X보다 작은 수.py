n, x = map(int, input().split())
a = list(input().split())
for i in a:
    if int(i) < x: print(i, end=" ")