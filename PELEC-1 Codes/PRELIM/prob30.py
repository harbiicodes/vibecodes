last = input("Last name: ")
first = input("First name: ")
mi = input("Middle initial: ")
income = float(input("Annual income: "))

if income <= 250000:
    tax = 0
elif income <= 400000:
    tax = (income-250000)*.20
elif income <= 800000:
    tax = 30000+(income-400000)*.25
elif income <= 2000000:
    tax = 130000+(income-800000)*.30
elif income <= 8000000:
    tax = 490000+(income-2000000)*.32
else:
    tax = 2410000+(income-8000000)*.35

print("Annual Withholding Tax:", tax)