import sys

st = sys.stdin.readline().strip()
lr = st.lower()
for _ in range(len(st)):
    if lr[_] == 'a' or lr[_] == 'e'or lr[_] =='i' or lr[_] =='o'or lr[_] =='u' or lr[_] == 'y':
        pass
    else:
        print(f".{lr[_]}", end="")
