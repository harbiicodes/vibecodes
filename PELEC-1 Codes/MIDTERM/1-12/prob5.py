num = int(input("Enter a three-digit number: "))
temp, total = num, 0
while temp > 0:
    digit = temp % 10
    total += digit ** 3
    temp //= 10
if total == num:
    print(f"{num} is an Armstrong number")
else:
    print(f"{num} is not an Armstrong number")