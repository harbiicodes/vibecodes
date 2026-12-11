income = float(input("Monthly income: "))

if income < 5000:
    c = "Poor"
elif income <= 30000:
    c = "Middle Class"
elif income <= 100000:
    c = "Upper Class"
else:
    c = "Wealthy"

print("Classification:", c)