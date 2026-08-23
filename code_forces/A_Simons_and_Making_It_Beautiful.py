import sys

def solve():
    # Read all tokens from standard input efficiently
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    idx = 1
    
    out = []
    for _ in range(t):
        n = int(input_data[idx])
        idx += 1
        
        # Read the permutation elements as strings
        p = input_data[idx : idx + n]
        idx += n
        
        n_str = str(n)
        
        # Find the index of the maximum element 'n'
        max_pos = p.index(n_str)
        
        # If 'n' is not already at the first position, swap it
        if max_pos != 0:
            p[0], p[max_pos] = p[max_pos], p[0]
            
        # Store the optimally modified permutation
        out.append(" ".join(p))
        
    # Print all outputs separated by newlines
    sys.stdout.write("\n".join(out) + "\n")

if __name__ == '__main__':
    solve()