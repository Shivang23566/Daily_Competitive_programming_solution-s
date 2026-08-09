import sys

n, h = map(int, sys.stdin.readline().strip().split())
st = list(sys.stdin.readline().strip().split())
x = 0
for _ in range(n):
    if int(st[_]) > h:
        x += 2
    else:
        x += 1

print(x)


