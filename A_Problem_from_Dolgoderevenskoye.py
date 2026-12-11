import sys

def solve():
    # Read all tokens from standard input
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    t = int(input_data[0])

    result = []

    for i in range(1,t+1):
        if int(input_data[i])%2 != 0:
            result.append("Yes")
        elif int(input_data[i])%4 != 0:
            result.append("No")
        else:
            result.append("Yes")

    print('\n'.join(result))

if __name__ == '__main__':
    solve()