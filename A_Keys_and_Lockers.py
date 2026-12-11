import sys

def solve():
    data = sys.stdin.read().split()
    idx = 0
    
    t = int(data[idx])
    idx += 1
    
    answers = []
    
    for _ in range(t):
        n = int(data[idx])
        idx += 1
        
        lockers = [int(x) for x in data[idx : idx + n]]
        idx += n
        
        whites = []

        for i in lockers:
            if i%3!=2:
                whites.append(i)
            
        whites.sort()
        if whites:
            answers.append(whites[0])
        else:
            answers.append(-1)
        
    print("\n".join(map(str, answers)))


solve()