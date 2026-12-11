def odd_even(num):
    if num % 2 == 0:
        print("The number is an even number")
    else:
        print("The number is an odd number")

def iden_num(num):
    if num == 0:
        print("The number is zero. Program terminated.")
        exit()
    elif num > 0:
        print("The number is positive")
    else:
        print("The number is negative")
    odd_even(num)


if __name__ == "__main__":
    num = int(input("Enter any number (+ or -): "))
    iden_num(num)