ot = float(input("Overtime hours: "))
dep = int(input("Dependents: "))

reg = 145.25*40
overtime = 145.25*1.5*ot
gross = reg+overtime

ss = gross*.07
tax = gross*.036
union = gross*.015
health = dep*50
total = ss+tax+union+health
net = gross-total

print("Regular:", reg)
print("Overtime:", overtime)
print("Gross:", gross)
print("Social Security:", ss)
print("Income Tax:", tax)
print("Union Dues:", union)
print("Health Insurance:", health)
print("Total Deductions:", total)
print("Net Pay:", net)