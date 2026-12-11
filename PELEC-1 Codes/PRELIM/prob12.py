a = int(input("num1: "))
b = int(input("num2: "))
c = int(input("num3: "))

print("Before:", a, b, c)

a = a+b+c
b = a-b-c
c = a-b-c
a = a-b-c

print("After:", a, b, c)