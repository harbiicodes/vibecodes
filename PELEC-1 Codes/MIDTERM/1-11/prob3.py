def reverse_num(num):
    rev = 0
    while num > 0:
        rev = rev * 10 + num % 10
        num = num // 10
    return rev


if __name__ == "__main__":
    num = int(input("Enter a four-digit number: "))
    rev = reverse_num(num)
    if num == rev:
        print(f"{num} is a palindrome")
    else:
        print(f"{num} is not a palindrome")