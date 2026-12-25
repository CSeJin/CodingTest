students = list(range(1, int(input())+1))
order_list = list(map(int, input().split()))

def move_rignt(ls, n):
    ls[n] = ls[n-1]

for idx, order in enumerate(order_list):
    index = idx
    temp = students[idx]
    for i in range(order):
        move_rignt(students, index)
        index -= 1
    students[index] = temp

print(*students)