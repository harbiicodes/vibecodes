class Circle:
    def __init__(self, radius):
        self.radius = radius

    def draw(self):
        print(f"\t\t Drawing a Circle with radius {self.radius}.")

class Square:
    def __init__(self, side):
        self.side = side

    def draw(self):
        print(f"\t\t Drawing a Square with side {self.side}:")
        for _ in range(self.side):
            print("\t\t " + "* " * self.side)

class Line:
    def __init__(self, length):
        self.length = length

    def draw(self):
        print(f"\t\t Drawing a Line with length {self.length}:")
        print("\t\t " + "-" * self.length)


def render(obj):
    obj.draw()


def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("\tValue must be positive. Try again.")
                continue
            return value
        except ValueError:
            print("\tPlease enter a whole number.")


if __name__ == "__main__":
    print("\n\t OOP Pillar #4 POLYMORPHISM")
    print("\n\t DUCK TYPING")

    radius = get_positive_int("\n\t Circle radius: ")
    side = get_positive_int("\t Square side: ")
    length = get_positive_int("\t Line length: ")

    objects = [ Circle(radius), Square(side), Line(length) ]

    print("\n\t Rendering objects...\n")
    for obj in objects:
        render(obj)
        print()
    print("\n\n")
