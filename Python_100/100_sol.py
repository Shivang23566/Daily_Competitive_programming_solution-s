import sys
# print("Solution to first User will input (3ages).Find the oldest one ")
# a, b, c = map(int, sys.stdin.readline().strip().split())
# if a > b and a > c:
#     print(a)
# elif b > a and b > c:
#     print(b)
# elif c > a and c > b:
#     print(c)

# print("Solution to 2nd Write a program that will convert celsius value to fahrenheit ")
# temp = int(input())
# far = (temp * 8) + 32
# print(far)

# print("Solution to 3rd User will input (2numbers).Write a program to swap the numbers ")
# a = input("enter first nu.: ")
# b = input("enter second nu.: ")
# c = int
# c = b
# b = a
# a = c
# print(f"now first nu. is {a} ")
# print(f"Now second nu. is {b}")

# print("Solution to 4th Write a program that will give you the sum of 3 digits ")
# a, b, c = map(int, sys.stdin.readline().strip().split())
# sum = a + b + c
# print(sum)

# print("Solution to 5th Write a program that will reverse a four digit number.Also it checks whether the reverse is true. ")
# a = list(input())
# rev = a[::-1]
# if a == rev:
#     print("reverse is true {a} == {b}")

# print(rev)

# print(" Solution to 6th Write a program that will tell whether the number entered by the user is odd or even.")
# a = int(input())
# if a % 2 == 0:
#     print(f"{a} is even")
# else:
#     print(f"{a} is odd")

# FIX THIS FUNCTION:
import sys

n = int(sys.stdin.readline().strip())

for ii in range(n):
 sum = 0
 n2 = int(sys.stdin.readline().strip())
 lis = list(map(int,sys.stdin.readline().strip().split()))
 pv = lis[0]
 sum += pv
 if len(lis) >1:
  for i in range(1,n2):
   sum += lis[i]
   if lis[i] == pv:
    break
   pv = lis[i]
 else:
    sum += pv
print(sum)