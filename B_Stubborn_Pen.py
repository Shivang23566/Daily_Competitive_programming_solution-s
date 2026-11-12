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
        n = int(input_data[idx])
        s = input_data[idx+1]
        idx += 2
        
        manual_switches = 0
        current_state = 'R'
        
        for char in s:
            if current_state != char:
                manual_switches += 1
            
            # The pen automatically switches to the opposite color 
            # of the character that was just written.
            if char == 'R':
                current_state = 'B'
            else:
                current_state = 'R'
                
        out.append(str(manual_switches))
            
    # Print all results separated by a newline for fast I/O
    print('\n'.join(out))

if __name__ == '__main__':
    solve()