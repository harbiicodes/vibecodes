class Shape:
    def __init__(self, name):
        self.name = name

    def description(self):
        print(f"\n\tThis is a {self.name}.")

    def area(self):
        return 0


class Rectangle(Shape):
    def __init__(self, name, length, width):
        super().__init__(name)
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


class Square(Rectangle):
    def __init__(self, name, side):
        super().__init__(name, side, side)
        self.side = side

    def area(self):
        return self.side * self.side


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

    print("\n\t OOP Pillar #3 INHERITANCE")

    print("\n\t** Enter Rectangle's Data **")
    length = get_positive("\n\tEnter Rectangle's Length: ")
    width = get_positive("\n\tEnter Rectangle's Width: ")
    rectangle = Rectangle("Rectangle", length, width)
    rectangle.description()
    print(f"\tArea: {rectangle.area():,.2f}")

    print("\n\t** Enter Square's Data **")
    side = get_positive("\n\tEnter Square's Side: ")
    square = Square("Square", side)
    square.description()
    print(f"\tArea: {square.area():,.2f}\n\n")
