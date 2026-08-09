import sys

def solve():
    # Read directly from stdin; .strip() is technically unnecessary 
    # for the logic but keeps things clean.
    n = int(sys.stdin.readline())
    s = sys.stdin.readline()
    
    # .count() is highly optimized in C and executes much faster than a Python loop
    a = s.count('A')
    half = n / 2
    
    if a > half:
        sys.stdout.write("Anton\n")
    elif a < half:
        sys.stdout.write("Danik\n")
    else:
        sys.stdout.write("Friendship\n")

if __name__ == '__main__':
    solve()