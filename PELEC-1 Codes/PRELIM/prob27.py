a = int(input("First number: "))
b = int(input("Second number: "))
op = input("Operator: ")

if op == "+": r = a+b
elif op == "-": r = a-b
elif op == "*": r = a*b
elif op == "/": r = a/b
elif op == "//": r = a//b
elif op == "%": r = a%b

print("Result:", r)