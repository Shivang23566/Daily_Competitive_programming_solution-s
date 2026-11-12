import sys

def solve():
    input = sys.stdin.read().strip().split()

    t = int(input[0])
    idx = 1

    result = []

    for _ in range(t):
        n = int(input[idx])
        st = input[idx+1]

        pv = st[0]
        sum = 1

        cl = 0

        for i in range(1,len(st)):

            if pv == st[i]:
                cl += 1
                pv = st[i]
            if cl == len(st):
                result.append("-1")
                continue

            if st[i] == "L" and pv == "R":
                result.append(sum)
                pv = st[i]
                continue
            if st[i] == "R" and pv == "L":
                result.append(str(sum))
                pv = st[i]
                continue
            
    sys.stdout.write("\n".join(result))

if __name__ == "__main__":
    solve()