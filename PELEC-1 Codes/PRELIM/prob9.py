p = float(input("Price: "))
pay = float(input("Payment: "))

d = p*.20
v = (p-d)*.12
c = p-d+v

print("Original:", p)
print("Discount:", d)
print("VAT:", v)
print("Total:", c)
print("Change:", pay-c)