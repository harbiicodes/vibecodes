while True:
    n = int(input("Enter a positive integer (101 to stop): "))
    if n == 101:
        break
    if n < 1:
        print("Positive integers only.")
        continue
    odd = even = sum_odd = 0
    prod_even = 1
    for i in range(1, n + 1):
        if i % 2 == 1:
            odd += 1
            sum_odd += i
        else:
            even += 1
            prod_even *= i
    print(f"Odd count: {odd}, Even count: {even}")
    print(f"Sum of odds: {sum_odd}")
    print(f"Product of evens: {prod_even}")