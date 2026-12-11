import sys

def solve():
    input_data = sys.stdin.read().split()
    t = int(input_data[0])
    idx = 1
    result = []

    for _ in range(t):
        st = input_data[idx + 1]
        idx += 2

        cn = 0
        for ch in st:
            if ch == st[0]:
                cn += 1
            else:
                break

        result.append(str(cn))

    print('\n'.join(result))

if __name__ == '__main__':
    solve()