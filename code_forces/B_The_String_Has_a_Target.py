import sys

def solve():
    # Read all input from standard input
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    t = int(input_data[0])
    out = []
    
    # Process each testcase
    # input_data[1], input_data[3]... are the lengths (which we can ignore in Python)
    # input_data[2], input_data[4]... are the strings
    for i in range(1, 2 * t, 2):
        s = input_data[i+1]
        
        # 1. Find the lexicographically smallest character in the string
        min_char = min(s)
        
        # 2. Find the rightmost index of this character
        idx = s.rindex(min_char)
        
        # 3. Move it to the front and concatenate the rest
        optimal_string = min_char + s[:idx] + s[idx+1:]
        out.append(optimal_string)
        
    # Print all results separated by a newline
    sys.stdout.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    solve()