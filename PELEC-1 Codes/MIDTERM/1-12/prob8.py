x = int(input("Input x: "))
y = int(input("Input y: "))
q, r = 0, x
while r >= y:
    r -= y
    q += 1
print(f"Quotient q = {q}")
print(f"Remainder r = {r}")