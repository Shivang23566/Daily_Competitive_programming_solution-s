import sys

read = sys.stdin.readline

def solve():
    t = int(read())
    outy = []

    for _ in range(t):
        n, x = map(int, read().split())
        nums = list(map(int, read().split()))

        prev = 0
        ops = []
        ok = True

        for val in nums:
            if val >= prev:
                prev = val
                ops.append('-')
                continue

            add_val = val + x
            mul_val = val * x

            best = None
            pick = ''

            if add_val >= prev:
                best = add_val
                pick = '+'
            if mul_val >= prev and (best is None or mul_val < best):
                best = mul_val
                pick = '*'

            if best is None:
                ok = False
                break

            prev = best
            ops.append(pick)

        outy.append("".join(ops) if ok else "-1")

    sys.stdout.write("\n".join(outy) + "\n")

if __name__ == "__main__":
    solve()