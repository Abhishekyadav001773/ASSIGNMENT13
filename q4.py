#Write a python script to print all Prime numbers between two given numbers (both
#value are exclusive

Start=int (input("Enter a number"))
End=int (input ("Enter a number"))

for num in range( Start+1, End):
    if num>1:
        is_prime=True
        for i in range(2,num):
            if num%i==0:
                is_prime=False
                break

        if is_prime:
                print (num, end=" ")
            


# # Input: two numbers
# start = int(input("Enter the lower bound (exclusive): "))
# end = int(input("Enter the upper bound (exclusive): "))

# # Loop through numbers between start and end
# for num in range(start + 1, end):
#     if num > 1:  # Prime numbers are greater than 1
#         is_prime = True
#         for i in range(2, num):
#             if num % i == 0:
#                 is_prime = False
#                 break
#         if is_prime:
#             print(num)
