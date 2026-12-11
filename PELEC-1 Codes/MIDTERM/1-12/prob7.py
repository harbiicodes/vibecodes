m = int(input("Input m: "))
n = int(input("Input n: "))
product = 0
for _ in range(n):
    print(f"{product} + {m} = {product + m}")
    product += m
print(f"{m} x {n} = {product}")