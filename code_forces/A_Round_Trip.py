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
        # Read R_0, X, D, n
        R0 = int(input_data[idx])
        X = int(input_data[idx+1])
        D = int(input_data[idx+2])
        n = int(input_data[idx+3])
        
        # Read the string of rounds
        s = input_data[idx+4]
        idx += 5
        
        current_rating = R0
        rated_rounds = 0
        
        for round_type in s:
            if round_type == '1':
                # Div 1 is ALWAYS rated
                rated_rounds += 1
                # Drop rating as much as possible to help future Div 2 rounds
                current_rating = max(0, current_rating - D)
                
            elif round_type == '2':
                # Div 2 is ONLY rated if current rating is less than X
                if current_rating < X:
                    rated_rounds += 1
                    # Drop rating as much as possible
                    current_rating = max(0, current_rating - D)
                else:
                    # Unrated round, rating cannot change
                    pass 
                    
        out.append(str(rated_rounds))
        
    print('\n'.join(out))

if __name__ == '__main__':
    solve()