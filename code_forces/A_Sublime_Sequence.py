import sys

def solve():
    input = sys.stdin.read().strip().split()

    t = int(input[0])
    idx = 1

    result = []

    for _ in range(t):
        x = int(input[idx])
        n = int(input[idx + 1])
        idx += 2

        sum = 0

        for i in range(n):
            if i%2 == 0:
                sum += x
            else:
                sum -= x
        result.append(str(sum))

    sys.stdout.write("\n".join(result))

if __name__ == "__main__":
    solve()