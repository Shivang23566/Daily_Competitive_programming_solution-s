import sys

get_line = sys.stdin.readline

def main():
    cases = int(get_line())
    bag = []

    for _ in range(cases):
        m = int(get_line())
        crates = list(map(int, get_line().split()))

        where = [0] * (m + 1)
        for i, val in enumerate(crates):
            where[val] = i

        at = 0
        steps = 0

        for pick in range(m, 0, -1):
            nxt = where[pick]
            steps += abs(at - nxt)
            at = nxt

        bag.append(str(steps))

    print("\n".join(bag))

main()