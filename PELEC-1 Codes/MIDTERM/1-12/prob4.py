N = int(input("Input N: "))
a, b = 1, 1
for _ in range(N):
    print(a, end=" ")
    a, b = b, a + b
print()