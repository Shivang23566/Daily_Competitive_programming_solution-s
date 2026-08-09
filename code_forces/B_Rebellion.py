import sys

n = int(sys.stdin.readline().strip())

for _ in range(n):
    sum = 0
    n2 = int(sys.stdin.readline().strip())
    lis = list(map(int,sys.stdin.readline().strip().split()))
    i = 0
    n3 = len(lis)
    j = n3-1
    while i < j:
        if lis[i] != 1:
            i += 1
        elif lis[j] != 0:
            j -= 1
        else:
            i += 1
            j -= 1
            sum += 1
    print(sum)