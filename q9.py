# Write a python script to calculate LCM of two numbers

num1=int (input("Enter a number(a)-:"))
num2=int (input("Enter a number(b)-:"))

if num1>num2:
    greater= num1
else:
    greater= num2

while True:
    if greater % num1==0 and greater %num2 ==0:
        print ("Lcm is",num1,"and",num2,"is",greater)
        break
    greater+=1


# # Input two numbers
# num1 = int(input("Enter first number: "))
# num2 = int(input("Enter second number: "))

# # Start from the greater of the two numbers
# if num1 > num2:
#     greater = num1
# else:
#     greater = num2

# # Loop until we find a common multiple
# while True:
#     if greater % num1 == 0 and greater % num2 == 0:
#         print("LCM of", num1, "and", num2, "is", greater)
#         break
#     greater += 1
