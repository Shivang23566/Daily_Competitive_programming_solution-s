def solve():
    """
    Reads the string b and reconstructs the original string a.
    a = b[0] + b[1] + b[3] + b[5] + ...
    """
    import sys
    # Read all test cases from standard input
    input = sys.stdin.read().split()
    if not input:
        return

    test_cases = int(input[0])
    results = []
    
    for i in range(1, test_cases + 1):
        b = input[i]
        
        # Initialize a list to store the characters of the reconstructed string a
        a_chars = []
        
        # 1. Always include b[0], which is a_1
        if len(b) >= 1:
            a_chars.append(b[0])
        
        # 2. Iterate through all odd indices (1, 3, 5, ...) and collect these characters.
        # These correspond to the unique parts of a_2, a_3, a_4, ...
        for j in range(1, len(b), 2):
            a_chars.append(b[j])
            
        results.append("".join(a_chars))

    sys.stdout.write('\n'.join(results) + '\n')

if __name__ == "__main__":
    solve()
