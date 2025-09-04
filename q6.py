#Write a python script to print first N prime numbers

prime__number=int (input("Enter a number"))
num = 2
while num < prime__number:
    is_prime = True
    i = 2
    while i * i <= num:
        if num % i == 0:
            is_prime = False
            break
        i += 1
    if is_prime:
        print(num, end=' ')
    num += 1