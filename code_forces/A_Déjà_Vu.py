import sys

def solve():
    input = sys.stdin.read().strip().split()

    t = int(input[0])
    idx = 1

    result = []

    for _ in range(t):
        st = input[idx]
        idx += 1

        tx = "a"

        se = set(st)
        pv = st[0]

        r1 = "s"

        if len(se) == 1 and pv == "a":
            result.append("NO")
            continue
        else:
            st1 = "a" + st
            r1 = st1[::-1]

        if st1 != r1:
            result.append("YES")
            result.append(st1)
        else:
            st1 = st + "a"
            result.append("YES")
            result.append(st1)




    sys.stdout.write("\n".join(result))

if __name__ == "__main__":
    solve()