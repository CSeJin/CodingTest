n = int(input())
    
class Stack:
    def __init__(self):
        self.list = list()
    
    def push(self, x):
        self.list.append(x)
        
    def pop(self):
        if len(self.list) == 0: print(-1)
        else: print(self.list.pop())
    
    def size(self):
        print(len(self.list))
    
    def empty(self):
        n = 1 if len(self.list) == 0 else 0
        print(n)
    
    def top(self):
        if len(self.list) == 0: print(-1)
        else: print(self.list[-1])

s = Stack()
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