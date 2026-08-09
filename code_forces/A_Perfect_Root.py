import sys

t = int(sys.stdin.readline().strip())

for i in range(t):
    n = int(sys.stdin.readline().strip())
    for j in range(1,n+1):
        print(j,end=" ")
    print()