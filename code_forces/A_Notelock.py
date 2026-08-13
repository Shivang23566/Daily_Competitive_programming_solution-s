import sys

t = int(sys.stdin.readline().strip())

for _ in range(t):
    n, k = map(int, sys.stdin.readline().strip().split())
    s = sys.stdin.readline().strip()
    
    pcn = 0
    last_one = -float('inf') 
    
    for i in range(n):
        if s[i] == '1':
            if i - last_one >= k:
                pcn += 1
        
            last_one = i
            
    print(pcn)