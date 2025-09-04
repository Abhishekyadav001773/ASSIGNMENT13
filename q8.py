# F₀ = 0

# F₁ = 1

# F₂ = F₁ + F₀ = 1

# F₃ = F₂ + F₁ = 2

# F₄ = F₃ + F₂ = 3

# Write a python script to print first N terms of a Fibonacci series

num=int (input("Enter a number to hoe many number you want to print fibonacci series-:"))

a=0
b=1

print("Fibonacci series is here")
for i in range (num):
    print (a, end=" ")
    c=a+b
    a=b
    b=c
