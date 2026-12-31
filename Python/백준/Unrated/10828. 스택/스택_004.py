"""
입력: 명령의 수 n과 명령들

- push x: x를 스택에 넣는다.
- pop: 스택에서 가장 위에 있는 정수를 빼고 그 수를 출력한다. 없으면 -1
- size: 정수의 개수를 출력한다.
- empty: 비어있으면 1, 아니면 0
- top: 스택 가장 위의 정수를 출력한다. 없으면 -1
"""

class Stack:
    def __init__(self):
        self.stack = list()
    
    def push(self, x):
        self.stack.append(x)
    
    def pop(self):
        if not self.stack:
            print(-1)
            return
        print(self.stack.pop())
    
    def size(self):
        print(len(self.stack))
    
    def empty(self):
        print(1 if not self.stack else 0)
    
    def top(self):
        if not self.stack:
            print(-1)
            return
        print(self.stack[-1])

n = int(input())
stack = Stack()
for _ in range(n):
    cmd = input().split()
    if cmd[0] == "push":
        stack.push(cmd[1])
    elif cmd[0] == "pop":
        stack.pop()
    elif cmd[0] == "size":
        stack.size()
    elif cmd[0] == "empty":
        stack.empty()
    elif cmd[0] == "top":
        stack.top()