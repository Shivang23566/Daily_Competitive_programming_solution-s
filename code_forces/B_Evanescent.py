import sys

n = int(sys.stdin.readline().strip())
for ii in range(n):
    n2 = int(sys.stdin.readline().strip())
    st = sys.stdin.readline().strip()
    sav = 1
    pv = st[0]
    pv_saving = 0
    si = 0
    for _ in range(1,len(st)):
        if st[_] != pv:
            sav += 1
            pv = st[_]
    for i in range(1,len(st) - 1):
        cost_before = (st[i-1] != st[i]) + (st[i] != st[i+1])
        cost_after = (st[i-1] != st[i+1])
        savings = cost_before - cost_after
        if pv_saving < savings:
            pv_saving = savings
            si = i
    print(sav - pv_saving)