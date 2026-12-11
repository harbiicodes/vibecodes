a = int(input("Input a: "))
b = int(input("Input b: "))
p = 1
for i in range(1, b + 1):
    exp = 0
    for j in range(1, a + 1):
        exp = exp + p
    p = exp
print(f"{a}^{b} = {p}")