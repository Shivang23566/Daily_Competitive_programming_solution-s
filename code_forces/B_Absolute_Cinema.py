import sys

def solve():
    input = sys.stdin.read().strip().split()

    t = int(input[0])
    idx = 1

    result = []

    for _ in range(t):
        n = int(input[idx])


        for i in range(n):
            arr1 = int(input[idx + 1])
            arr2 = int(input[idx + 2])
            idx += 3
            a = max(arr1)

            sum = 0
            for x in arr2:
                sum += x
            sum += a
            result.append(sum)

    sys.stdout.write("\n".join(result))
            

if __name__ == "__main__":
    solve()