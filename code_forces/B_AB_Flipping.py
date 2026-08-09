import sys

t = int(sys.stdin.readline().strip())

for i in range(t):
    n = int(sys.stdin.readline().strip())
    st = sys.stdin.readline().strip()
    f_a = st.find("A")
    f_b = st.rfind("B")
    if f_a != -1 and f_b != -1 and f_a < f_b:
        print(f_b - f_a)
    else:
        print(0)