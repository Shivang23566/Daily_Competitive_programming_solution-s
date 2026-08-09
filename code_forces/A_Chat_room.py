import sys

s = sys.stdin.readline().strip()
target = "hello"
j = 0

for char in s:
    if char == target[j]:
        j += 1 
        
    if j == 5: 
        print("YES")
        sys.exit() 

print("NO")