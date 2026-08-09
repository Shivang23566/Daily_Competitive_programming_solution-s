import sys

n = int(sys.stdin.readline().strip())

for i in range(n):
    n2 = int(sys.stdin.readline().strip())
    lis = list(map(int, sys.stdin.readline().strip().split()))
    mx = max(lis, key=lis.count)
    m_cn = lis.count(mx)
    lis1 = [x for x in lis if x != mx]
    o_ln = len(lis1)
    o_sm = sum(lis1)
    sm = 0
    if m_cn  <= (o_ln + 2):
      for _ in lis:
        sm += _
    if m_cn  <= (o_ln + 2):
       print(sm)
    else:
       print(o_sm + (mx*(o_ln + 2)))

