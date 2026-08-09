import sys

st = list(sys.stdin.readline().strip())
c0 = 0
c1 = 0

for _ in range(len(st)):
    if st[_] == '0':
        if c1 >= 7:
            break
        else:
            c1 = 0
            c0 += 1
    elif st[_] == '1':
        if c0 >= 7:
            break   
        else:
            c0 = 0
            c1 += 1

if c1 >= 7 or c0 >= 7:
    sys.stdout.write("YES")
else:
    sys.stdout.write("NO")
