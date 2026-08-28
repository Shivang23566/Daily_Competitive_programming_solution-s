import sys

def solve():
    # Read all input from standard input
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    idx = 1
    
    out = []
    for _ in range(t):
        n = int(input_data[idx])
        k = int(input_data[idx+1])
        s = input_data[idx+2]
        idx += 3
        
        # If the number of piggies is strictly less than 2*k, it is mathematically impossible
        if n < 2 * k:
            out.append(-1)
        else:
            flips = 0
            
            # The first k piggies MUST be facing Right ('R')
            for i in range(k):
                if s[i] == 'L':
                    flips += 1
                    
            # The last k piggies MUST be facing Left ('L')
            for i in range(n - k, n):
                if s[i] == 'R':
                    flips += 1
                    
            out.append(flips)
            
    # Print the answers for all test cases
    for ans in out:
        print(ans)

if __name__ == '__main__':
    solve()