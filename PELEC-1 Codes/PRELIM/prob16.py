n = float(input("Number: "))
i = int(n)

if n > i:
    floor, ceil = i, i+1
elif n < i:
    floor, ceil = i-1, i
else:
    floor = ceil = i

print("Real:", n)
print("Floor:", floor)
print("Ceiling:", ceil)