students = int(input())
orders = list(map(int, input().split()))
line = []

for i in range(1, students+1):
    line.insert(len(line) - orders[i-1], i)
    
print(*line)