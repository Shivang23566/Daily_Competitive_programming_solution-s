import sys

def solve():
    input_data = sys.stdin.read().split()
    t = int(input_data[0])
    idx = 1
    out = []

    for _ in range(t):
        n = int(input_data[idx])
        s = input_data[idx+1]
        idx += 2

        blocks = 0
        in_mismatch_block = False

        for i in range(n // 2):
            if s[i] != s[n-1-i]:
                if not in_mismatch_block:
                    blocks += 1
                    in_mismatch_block = True
            else:
                in_mismatch_block = False

        if blocks <= 1:
            out.append("Yes")
        else:
            out.append("No")

    print('\n'.join(out))

if __name__ == "__main__":
    solve()