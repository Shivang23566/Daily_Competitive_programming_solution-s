import sys

def solve():
    read = sys.stdin.readline
    t = int(read())
    out = []

    opposite_boxed = {'L': 'R', 'R': 'L', 'U': 'D', 'D': 'U'}

    for _ in range(t):
        n = int(read())
        s = read().strip()

        ans = 0
        run_len = 1  # number of consecutive same-axis moves ending at i - 1

        for i in range(1, n):
            prev_dirtry = s[i - 1]
            curr_dir = s[i]

            if curr_dir == prev_dirtry:
                run_len += 1
            elif curr_dir == opposite_boxed[prev_dirtry]:
                ans += run_len
                run_len += 1
            else:
                # switched between horizontal and vertical axes
                run_len = 1

        out.append(str(ans))

    sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__":
    solve()