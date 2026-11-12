import sys

def solve():
    # Read all tokens from standard input
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    t = int(input_data[0])
    out = []
    idx = 1
    
    # Process each test case
    for _ in range(t):
        a = int(input_data[idx])
        b = int(input_data[idx+1])
        c = int(input_data[idx+2])
        idx += 3
        
        # Check if they form a sequence of consecutive integers
        if b - a == 1 and c - b == 1:
            out.append("YES")
        else:
            out.append("NO")
            
    # Print all results separated by a newline for fast I/O
    print('\n'.join(out))

if __name__ == '__main__':
    solve()