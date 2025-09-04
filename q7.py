# Write a python script to check whether a given pair of numbers are co-Prime
# numbers or not.

#
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

gcd = 1    #gcd(greatest common divisor)
for i in range(2, min(a, b) + 1):
    if a % i == 0 and b % i == 0:
        gcd = i
        break

if gcd == 1:
    print("Co-prime")
else:
    print("Not co-prime")
