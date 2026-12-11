def Get_Oprtr():
    op = input("Enter operator (*, /, //, %, +, -): ")
    if op not in ("*", "/", "//", "%", "+", "-"):
        print("Invalid operator. Program terminated.")
        exit()
    return op

def calc_result(a, b, op):
    if op in ("/", "//", "%") and b == 0:
        return None
    match op:
        case "*":
            result = a * b
        case "/":
            result = a / b
        case "//":
            result = a // b
        case "%":
            result = a % b
        case "+":
            result = a + b
        case "-":
            result = a - b
    return result


if __name__ == "__main__":
    num1 = int(input("Enter first integer: "))
    num2 = int(input("Enter second integer: "))
    op = Get_Oprtr()
    result = calc_result(num1, num2, op)
    if result is None:
        print("Cannot divide by zero")
    else:
        print(f"{num1} {op} {num2} = {result}")