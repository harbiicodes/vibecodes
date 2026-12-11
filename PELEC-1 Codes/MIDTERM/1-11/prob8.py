def add_numbers(a, b):
    return a + b

def multiply_numbers(m, n):
    product = 0
    for _ in range(n):
        product = add_numbers(product, m)
    return product

def power_numbers(a, b):
    p = 1
    for _ in range(b):
        p = multiply_numbers(p, a)
    return p


if __name__ == "__main__":
    a = int(input("Input a: "))
    b = int(input("Input b: "))
    p = power_numbers(a, b)
    print(f"{a}^{b} = {p}")