s = int(input("Seconds: "))

h = s//3600
m = (s%3600)//60
s = s%60

print(f"{h}:{m:02d}:{s:02d}")