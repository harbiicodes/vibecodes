def multiplication_table(n, m):
    print(f"{n} X {m} Multiplication Table")
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            print(f"{i * j:<4}", end="")
        print()


if __name__ == "__main__":
    n = int(input("Input the value of n: "))
    m = int(input("Input the value of m: "))
    multiplication_table(n, m)