N = int(input("Input N: "))
Q = 1
for k in range(1, N + 1):
    term = k / (k + 1)
    if k % 2 == 1:
        Q += term
    else:
        Q -= term
print(f"Q = {Q}")