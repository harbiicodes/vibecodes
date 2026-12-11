PI = 3.1416

def get_diam(r):
    return 2 * r

def get_circum(r):
    return 2 * PI * r

def get_area(r):
    return PI * r ** 2


if __name__ == "__main__":
    radius = float(input("Enter the radius: "))
    diameter = get_diam(radius)
    circumference = get_circum(radius)
    area = get_area(radius)
    print(f"Diameter = {diameter:.2f}")
    print(f"Circumference = {circumference:.2f}")
    print(f"Area = {area:.2f}")