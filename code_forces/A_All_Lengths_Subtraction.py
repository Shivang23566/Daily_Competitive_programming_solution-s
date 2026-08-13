import sys

def solve():
    # Read all input from standard input
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    idx = 1
    
    results = []
    for _ in range(t):
        n = int(input_data[idx])
        # Parse the permutation array
        p = [int(x) for x in input_data[idx+1 : idx+1+n]]
        idx += n + 1
        
        # 1. Find the index of the maximum element 'n'
        max_idx = p.index(n)
        
        is_valid = True
        
        # 2. Elements before 'n' must be strictly increasing
        for i in range(max_idx):
            if p[i] > p[i+1]:
                is_valid = False
                break
                
        # 3. Elements after 'n' must be strictly decreasing
        if is_valid:
            for i in range(max_idx, n - 1):
                if p[i] < p[i+1]:
                    is_valid = False
                    break
                
        # 4. Record the result
        if is_valid:
            results.append("YES")
        else:
            results.append("NO")
            
    # Print all results separated by newlines for efficiency
    print('\n'.join(results))

if __name__ == '__main__':
    solve()