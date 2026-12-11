pop, year = 1_000_000, 2025
print(f"{'Year':<8}{'Population':>12}")
print(f"{year:<8}{pop:>12,.0f}")
while pop <= 1_500_000:
    pop *= 1.018
    year += 1
    print(f"{year:<8}{pop:>12,.0f}")
print(f"Population exceeds 1,500,000 in {year}")