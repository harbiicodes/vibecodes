def subtract_numbers(a, b):
    return a - b

def divide_numbers(x, y):
    q, r = 0, x
    while r >= y:
        r = subtract_numbers(r, y)
        q = q + 1
    return q, r


if __name__ == "__main__":
    x = int(input("Input x: "))
    y = int(input("Input y: "))
    q, r = divide_numbers(x, y)
    print(f"Quotient q = {q}")
    print(f"Remainder r = {r}")