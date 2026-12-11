import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

class Square:
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

class Triangle:
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


def get_positive(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("\tValue must be positive. Try again.")
                continue
            return value
        except ValueError:
            print("\tPlease enter valid number.")


if __name__ == "__main__":
    print("\n\t OOP Pillar #4 POLYMORPHISM")
    print("\n\t AREA CALCULATOR")

    print("\n\t** Circle **")
    radius = get_positive("\t Radius: ")
    print("\n\t** Square **")
    side = get_positive("\t Side: ")
    print("\n\t** Triangle **")
    base = get_positive("\t Base: ")
    height = get_positive("\t Height: ")

    shapes = [ Circle(radius), Square(side), Triangle(base, height) ]

    for shape in shapes:
        print(f"\t\t {type(shape).__name__} area: {shape.area():,.2f}")
    print("\n\n\n\n")
