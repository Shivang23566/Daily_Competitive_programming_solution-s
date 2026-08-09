import sys

n = int(sys.stdin.readline().strip())

for i in range(n):
    x, y, z = map(int,sys.stdin.readline().strip().split())
    token = [x,y,z]
    sum = 0
    while True:
        if token[0] == token[1] or token[0] == token[2] or token[1] == token[2]:
                break
        else:
            maxi = max(token)
            mx_i = token.index(maxi)
            mini = min(token)
            mn_i = token.index(mini)
            token[mx_i] -= 1
            token[mn_i] += 1
            sum += 1   
    print(sum)

