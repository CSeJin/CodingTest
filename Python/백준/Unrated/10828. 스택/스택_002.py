st = []

for _ in range(int(input())):
    cmd = input().split()
    if cmd[0] == "push":
        st.append(cmd[1])
    elif cmd[0] == "pop":
        print(st.pop() if st else -1)
    elif cmd[0] == "size":
        print(len(st))
    elif cmd[0] == "empty":
        print(0 if st else 1)
    elif cmd[0] == "top":
        print(st[-1] if st else -1)