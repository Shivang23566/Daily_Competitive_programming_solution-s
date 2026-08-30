import sys
def solve():
    # Read all input tokens into a list
    input_tokens = sys.stdin.read().strip().split()
    if not input_tokens:
        return

    idx = 0 # Start index pointer at the beginning of the token list
    
    try:
        # The first element is T, the number of test cases
        t = int(input_tokens[idx])
        idx += 1
    except IndexError:
        # Handle case where input might be empty or malformed
        return

    result = []
    
    for _ in range(t):
        # --- Input Reading for Test Case ---
        
        if idx >= len(input_tokens) - 2:
            # Safety break if we run out of tokens unexpectedly
            break
            
        try:
            # Read N (number of words) and M (number of abbreviations)
            n = int(input_tokens[idx])
            m = int(input_tokens[idx + 1])
            idx += 2 # Advance past N and M
        except IndexError:
            # If we cannot read N or M, stop processing test cases
            break

        # --- Vocabulary Setup (Reading N words) ---
        vl = set() # Use a set to store unique starting letters
        start_word_index = idx
        end_word_index = idx + n - 1
        
        for i in range(n):
            try:
                st = input_tokens[idx + i]
                # We only care about the first letter
                vl.add(st[0].upper()) 
            except IndexError:
                # Should not happen if N is accurate, but good practice
                print("Error reading vocabulary.")
                return

        idx += n # Advance index past all N words (Crucial step 1)

        # --- Abbreviation Check (Reading M abbreviations) ---
        is_valid = True
        
        for i2 in range(m):
            try:
                abb = input_tokens[idx + i2].upper() # Read abbreviation and make it uppercase
            except IndexError:
                # Ran out of tokens before checking all M abbreviations
                break

            is_case_valid = True
            for char in abb:
                if char not in vl:
                    is_case_valid = False
                    break # Break out of the inner character loop (i3)
            
            # If any single abbreviation fails, set the flag and stop checking abbreviations
            if not is_case_valid:
                is_valid = False
                break # Break out of the outer abbreviation loop (i2)

        idx += m # Advance index past all M abbreviations (Crucial step 2)


        # --- Determine Result for Current Test Case ---
        if is_valid and n > 0 and m == 0:
             # Special case check: If there are words but no abbreviations, it's always YES.
            result.append("YES")
        elif is_valid:
            result.append("YES")
        else:
            result.append("NO")

    sys.stdout.write('\n'.join(result) + '\n')


if __name__ == "__main__":
    solve()
