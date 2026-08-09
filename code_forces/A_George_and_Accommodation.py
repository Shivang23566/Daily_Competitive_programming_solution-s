import sys

n = int(sys.stdin.readline().strip())
r = 0
for _ in range(n):
    p, q = map(int, sys.stdin.readline().strip().split())
    if p < q and (q-p) >= 2:
        r += 1
sys.stdout.write(str(r))
