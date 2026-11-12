import sys
#This code took my soul officialy 
# why the hell the custom checker fails but the codefoces server have dynamic checker which can pass the test case
# i hate the assembly lang
def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    t = int(input_data[0])
    out = []
    idx = 1

    for _ in range(t):
        n = int(input_data[idx])
        idx += 1
        freq = {}
        for i in range(idx, idx + n):
            val = int(input_data[i])
            freq[val] = freq.get(val, 0) + 1
        idx += n
        L = []
        M = []
        R = []
        for val in sorted(freq.keys()):
            count = freq[val]
            
            L.append(val)
            
            if count >= 2:
                R.append(val)
                for _ in range(count - 2):
                    M.append(val)

        R.reverse()

        max_visible = len(L) + len(R)
        out.append(str(max_visible))

        arrangement = L + M + R
        out.append(" ".join(map(str, arrangement)))

    print("\n".join(out))

if __name__ == '__main__':
    solve()