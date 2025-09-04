# Write a python script to check whether a given number is Prime or not
# Prime check without using functions

num = int(input("Enter a number: "))
is_prime = True  # Assume it's prime unless proven otherwise

if num <= 1:
    is_prime = False
else:
    i = 2
    while i*i  <= num:
        if num % i == 0:
            is_prime = False
            break
        i += 1

if is_prime:
    print(num, "is a Prime number.")
else:
    print(num, "is NOT a Prime number.")

