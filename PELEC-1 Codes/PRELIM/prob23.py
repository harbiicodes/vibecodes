a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))

if b <= a <= c or c <= a <= b:
    mid = a
elif a <= b <= c or c <= b <= a:
    mid = b
else:
    mid = c

print("Middle:", mid)