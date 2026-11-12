import sys

def solve_testcase():
    """
    Reads one test case (N, A, B, C) from stdin and determines if a valid 
    template character can be found at every position.
    Returns the result string ("YES" or "NO").
    """
    # Read N 
    try:
        line = sys.stdin.readline()
        if not line: return None, False

        N_str = line.strip()
        if not N_str:
            return None, False
        N = int(N_str)
    except ValueError:
        # Handling case where N is unreadable
        return "NO", True # Treat as failure if input structure breaks here

    # Read A, B, C
    a = sys.stdin.readline().strip()
    b = sys.stdin.readline().strip()
    c = sys.stdin.readline().strip()

    if len(a) != N or len(b) != N or len(c) != N:
        # Should not happen if input is well-formed, but defensive check.
        return "NO", True 


    # Core logic: Check every position i
    for i in range(N):
        ai, bi, ci = a[i], b[i], c[i]

        found_valid_t_i = False

        # --- Scenario 1: Lowercase template t_i=x ---
        # For A and B to match: a_i = x AND b_i = x. Requires a_i == b_i.
        # For C NOT to match: c_i must equal l(t_i) (the failure condition). 
        # Wait, the note implies that failure happens when s_i = l(t_i). 
        # Example 1: A='a', B='b', C='c'. Template 'C'. Lower is 'c'. c_0 = 'c'. They match -> NO MATCH.
        
        # Re-read the note carefully: "The first letter of string c equals 'c', so it doesn't match."
        # If T="C" (lower='c'). String s='c'. 
        # Rule: s matches if s != l(T). 
        # Since 'c' == 'c', the rule fails, therefore C does NOT MATCH.
        # This confirms that for failure, we need s_i = l(t_i).

        # P_L (Lowercase t_i=x): Must use x = a_i = b_i. 
        # For C to fail: c_i must equal x.
        p_l = (ai == bi) and (ci == ai)
        
        if p_l:
            found_valid_t_i = True
        else:
             # --- Scenario 2: Uppercase template t_i=X, l(X)=x ---
             # For A and B to match: a_i != x AND b_i != x. (Must differ from the lowercase version of T)
             # For C NOT to match: c_i must equal x.
             
             # Let x = c_i, since this is required for C to fail matching. 
             x = ci # We set l(T) to c_i
            
             p_u = (ai != x) and (bi != x)

             if p_u:
                found_valid_t_i = True
        
        # If no valid template character exists for this position, fail immediately.
        if not found_valid_t_i:
            return "NO", True

    return "YES", True


def main():
    """
    Handles multiple test cases by reading T first and looping solve_testcase.
    """
    input_lines = sys.stdin.readlines()
    if not input_lines: return

    # The first line is T (number of test cases)
    try:
        T = int(input_lines[0].strip())
    except ValueError:
        return 

    output = []
    line_index = 1
    
    for _ in range(T):
        if line_index >= len(input_lines):
            break
        
        # Prepare the input block for the test case starting at current index
        try:
            N = int(input_lines[line_index].strip())
            a = input_lines[line_index + 1].strip()
            b = input_lines[line_index + 2].strip()
            
            # --- Core logic simulation using the read lines ---

            is_possible = True
            for i in range(N):
                ai, bi, ci = a[i], b[i], c[i]

                found_valid_t_i = False

                # Scenario 1: Lowercase template t_i=x. Requires A=B=C=x for failure of C.
                # Constraints: (a_i == b_i) AND (c_i == a_i)
                p_l = (ai == bi) and (ci == ai)
                
                if p_l:
                    found_valid_t_i = True
                else:
                     # Scenario 2: Uppercase template t_i=X, l(X)=x. Requires C=x for failure of C.
                     # Constraints: (a_i != c_i) AND (b_i != c_i)
                    p_u = (ai != ci) and (bi != ci)

                    if p_u:
                        found_valid_t_i = True
                
                if not found_valid_t_i:
                    is_possible = False
                    break
            
            output.append("YES" if is_possible else "NO")

        except IndexError:
            # Ran out of required lines for a full test case
            break
        finally:
            line_index += 3
    
    sys.stdout.write('\n'.join(output) + '\n')


if __name__ == "__main__":
    main()

