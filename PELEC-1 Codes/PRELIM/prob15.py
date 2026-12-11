a = int(round(float(input("Amount: "))*100))

for d in [5000, 2000, 1000, 500, 100, 25]:
    n = a//d
    if n:
        print(d/100, "x", n)
    a %= d