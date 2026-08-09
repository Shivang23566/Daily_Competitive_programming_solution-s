import sys

s = sys.stdin.readline().strip()
t = sys.stdin.readline().strip()

if s[::-1] == t:
    print("YES")
else:
    print("NO")