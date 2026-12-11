def add_numbers(a, b):
    return a + b

def multiply_numbers(m, n):
    product = 0
    for _ in range(n):
        product = add_numbers(product, m)
    return product


if __name__ == "__main__":
    m = int(input("Input m: "))
    n = int(input("Input n: "))
    product = multiply_numbers(m, n)
    print(f"{m} x {n} = {product}")