kg = float(input("Weight (kg): "))
ft = int(input("Height (feet): "))
inch = float(input("Height (inches): "))
age = int(input("Age: "))

lb = kg*2.20462
h = ft*12+inch

f = 655+4.3*lb+4.7*h-4.7*age
m = 66+6.3*lb+12.9*h-6.8*age

print("\nHARRIS-BENEDICT RESULTS")
print("Woman BMR:", f)
print("Woman chocolate bars:", f/230)
print("Man BMR:", m)
print("Man chocolate bars:", m/230)