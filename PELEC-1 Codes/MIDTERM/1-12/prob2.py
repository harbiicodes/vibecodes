salary, total = 1, 0
for day in range(1, 31):
    total += salary
    last = salary
    salary *= 2
print(f"Salary on day 30: {last:,} pesos")
print(f"Total after 30 days: {total:,} pesos")
# 536,870,912 and 1,073,741,823