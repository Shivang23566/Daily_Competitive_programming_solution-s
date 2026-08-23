import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    idx = 1
    
    results = []
    
    for _ in range(t):
        n = int(input_data[idx])
        k = int(input_data[idx+1])
        s = input_data[idx+2]
        idx += 3
        
        operations = 0
        i = 0
        while i < n:
            if s[i] == 'B':
                operations += 1
                i += k
            else:
                i += 1
                
        results.append(str(operations))
        
    sys.stdout.write('\n'.join(results) + '\n')

if __name__ == '__main__':
    solve()