import sys

def solve():
    # Read all lines from standard input
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    t = int(input_data[0])
    results = []
    
    for i in range(1, t + 1):
        s = input_data[i]
        n = len(s)
        
        # Calculate the total value of all characters in the string
        total_sum = sum(ord(c) - ord('a') + 1 for c in s)
        
        if n % 2 == 0:
            # If length is even, Alice takes the whole string
            results.append(f"Alice {total_sum}")
        else:
            if n == 1:
                # If length is 1, Alice can't take anything, Bob takes it
                results.append(f"Bob {total_sum}")
            else:
                # Alice takes all but the smallest of the two end characters
                left_val = ord(s[0]) - ord('a') + 1
                right_val = ord(s[-1]) - ord('a') + 1
                bob_score = min(left_val, right_val)
                
                alice_score = total_sum - bob_score
                diff = alice_score - bob_score
                
                results.append(f"Alice {diff}")
                
    # Print all results separated by a newline
    sys.stdout.write('\n'.join(results) + '\n')

if __name__ == '__main__':
    solve()