import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    idx = 1
    
    out = []
    for _ in range(t):
        n = int(input_data[idx])
        k = int(input_data[idx+1])
        idx += 2
        
        counts = [0] * (n + 1)
        score = 0
        
        for _ in range(n):
            x = int(input_data[idx])
            idx += 1
            
            target = k - x
            
            if 1 <= target <= n and counts[target] > 0:
                counts[target] -= 1
                score += 1
            else:
                counts[x] += 1
                
        out.append(str(score))
        
    sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    solve()