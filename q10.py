# Write a python script to calculate HCF of two numbers

a=int (input("Enter a  number(a)-:"))
b=int (input("Enter a number ((b)-:)"))

while  b !=0:
        temp=b
        b=a%b
        a=b
print ("Hcf is",a)
   
