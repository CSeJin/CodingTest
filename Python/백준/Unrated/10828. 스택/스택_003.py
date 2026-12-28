"""
입력
1. 명령의 개수 n
2. n개의 줄 동안 명령이 주어짐

명령
1. push x: 정수 x를 스택에 넣는다
2. pop: 스택 가장 위 정수를 빼고 출력한다. 아무것도 없으면 -1
3. size: 스택 정수의 개수를 출력
4. empty: 비어있으면 1, 아니면 0을 출력한다.
5. top: 가장 위에 있는 정수를 출력한다. 아무것도 없으면 -1
"""

class Stack:
    def __init__(self):
        self.lst = list()
    
    def push(self, x):
        self.lst.append(x)
    
    def pop(self):
        if not self.lst:
            print(-1)
            return
        print(self.lst.pop())
    
    def size(self):
        print(len(self.lst))
    
    def empty(self):
        print(1) if not self.lst else print(0)
    
    def top(self):
        if not self.lst:
            print(-1)
            return
        print(self.lst[-1])

s = Stack()
n = int(input())
for _ in range(n):
    cmd = input().split()
    if cmd[0] == "push":
        s.push(cmd[1])
    elif cmd[0] == "pop":
        s.pop()
    elif cmd[0] == "size":
        s.size()
    elif cmd[0] == "empty":
        s.empty()
    elif cmd[0] == "top":
        s.top()