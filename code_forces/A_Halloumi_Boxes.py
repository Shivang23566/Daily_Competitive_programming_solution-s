import sys

n = int(sys.stdin.readline().strip())

def isSorted(arr,a):
    for i in range(1,a):
        if arr[i] < arr[i-1]:
            return False
    return True

for _ in range(n):
    a, b = map(int, sys.stdin.readline().strip().split())
    arr = list(map(int,sys.stdin.readline().strip().split()))
    if isSorted(arr,a):
        print("YES")
    elif b >= 2:
        print("YES")
    else:
        print("NO")
        