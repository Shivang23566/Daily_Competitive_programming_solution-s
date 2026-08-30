import sys

def solve():
    input = sys.stdin.read().strip().split()

    t = int(input[0])
    idx = 1

    result = []

    for _ in range(t):
        n = int(input[idx])
        st = input[idx + 1]
        idx += 2

        sec = 0
        cn = 0
        mx_cn = 0

        for x in st:
            if x == "#":
                cn += 1
                if cn > mx_cn:
                    mx_cn = cn
            elif x == "*":
                cn = 0
        sec = (mx_cn + 1) // 2
        result.append(str(sec))
    sys.stdout.write("\n".join(result))



if __name__ == "__main__":
    solve()