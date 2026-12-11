import math
import os
from abc import ABC, abstractmethod

INDENT = "    "
WIDTH = 28   # inner width of the menu boxes


# ======================================================================
#  Screen helpers
# ======================================================================
def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def box(lines, align="left"):
    """Print lines inside a double-line box."""
    print(INDENT + "╔" + "═" * WIDTH + "╗")
    for line in lines:
        if align == "center":
            body = line.center(WIDTH)
        else:
            body = ("  " + line).ljust(WIDTH)
        print(INDENT + "║" + body + "║")
    print(INDENT + "╚" + "═" * WIDTH + "╝")


def show_main_menu():
    clear_screen()
    print()
    print(INDENT + "OBJECT-ORIENTED PROGRAMMING".center(WIDTH + 2))
    print(INDENT + "THE FOUR PILLARS".center(WIDTH + 2))
    print()
    box(["MAIN MENU"], align="center")
    box(["1. Encapsulation",
         "2. Abstraction",
         "3. Inheritance",
         "4. Polymorphism",
         "5. Exit"])
    print()


def pillar_banner(number, name, problem):
    clear_screen()
    print()
    box([f"OOP PILLAR #{number}", name.upper()], align="center")
    print(f"\n\t{problem}")


def wait_for_enter():
    input("\n\tPress Enter to return to the Main Menu...")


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


# ======================================================================
#  Pillar 1: ENCAPSULATION  -  Student Score Record
# ======================================================================
class Student:
    def __init__(self, name):
        self.name = name
        self.__scores = []

    def add_score(self, score):
        if score < 0 or score > 100:
            print(f"\t Score must be from 0 to 100. You entered: {score}")
            return False

        self.__scores.append(score)
        print(f"\n\t\t Score {score:,.2f} added.")
        return True

    def calc_avg_score(self):
        if len(self.__scores) == 0:
            print("\t\t No scores recorded yet.")
            return 0.0

        average = sum(self.__scores) / len(self.__scores)
        print(f"\t\tStudent Name: {self.name}")
        print(f"\t\tNumber of Scores: {len(self.__scores)}")
        print(f"\t\tAverage Score: {average:,.2f}")
        return average


def run_encapsulation():
    pillar_banner(1, "Encapsulation", "STUDENT SCORE RECORD")
    name = input("\n\tStudent name: ").strip()
    student = Student(name)

    while True:
        print("\n\t\t MENU")
        print("\t 1. Add Score")
        print("\t 2. Compute Average Score")
        print("\t 3. Back to Main Menu")

        choice = input("\tChoose option 1-3: ").strip()

        if choice == "1":
            try:
                score = float(input("\n\tEnter Score (0-100): "))
                student.add_score(score)
            except ValueError:
                print("\tPlease enter valid score.")

        elif choice == "2":
            print("\n\t*** Student Average *")
            print("\t=============================")
            student.calc_avg_score()

        elif choice == "3":
            break

        else:
            print("\n\tInvalid Option. Please Choose 1, 2, or 3 only.")

    wait_for_enter()


# ======================================================================
#  Pillar 2: ABSTRACTION  -  Animal Sound
# ======================================================================
class Animal(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):
    def sound(self):
        print(f"\n\t{self.name} the Dog says: WOOF! WOOF!")


class Cat(Animal):
    def sound(self):
        print(f"\n\t{self.name} the Cat says: MEOW! MEOW!")


class Cow(Animal):
    def sound(self):
        print(f"\n\t{self.name} the Cow says: MOO! MOO!")


def run_abstraction():
    pillar_banner(2, "Abstraction", "ANIMAL SOUND")

    menu = {
        "1": Dog,
        "2": Cat,
        "3": Cow
    }

    while True:
        print("\n\tANIMAL MENU")
        print("\t 1. Dog")
        print("\t 2. Cat")
        print("\t 3. Cow")
        print("\t 0. Back to Main Menu")
        choice = input("\tSelect an Animal: ").strip()

        if choice == "0":
            break

        animal_class = menu.get(choice)

        if animal_class is None:
            print("\n\tInvalid choice. Please try again.")
            continue

        name = input("\tEnter the animal's name: ").strip()
        animal = animal_class(name)
        print(f"\n\tYou selected: {type(animal).__name__}")
        animal.sound()

    wait_for_enter()


# ======================================================================
#  Pillar 3: INHERITANCE  -  Animal Hierarchy
# ======================================================================
class Creature:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"\n\t{self.name} is eating.")


class Mammal(Creature):
    def __init__(self, name, fur_color):
        super().__init__(name)
        self.fur_color = fur_color

    def note(self):
        print(f"\tNote: {self.name} is a warm-blooded {self.fur_color}")


class Bird(Creature):
    def __init__(self, name, can_fly):
        super().__init__(name)
        self.can_fly = can_fly

    def note(self):
        if self.can_fly:
            print(f"\tNote: {self.name} can fly")
        else:
            print(f"\tNote: {self.name} cannot fly")


def run_inheritance():
    pillar_banner(3, "Inheritance", "ANIMAL HIERARCHY")

    print("\n\t** Enter Mammal's Data **")
    m_name = input("\n\tEnter Mammal's Name: ").strip()
    fur = input("\n\tEnter Mammal's Fur Color: ").strip()
    mammal = Mammal(m_name, fur)
    mammal.eat()
    mammal.note()

    print("\n\t** Enter Bird's Data **")
    b_name = input("\n\tEnter Bird's Name: ").strip()
    while True:
        answer = input("\n\tCan the bird fly? (yes/no): ").strip().lower()
        if answer in ("yes", "y"):
            fly = True
            break
        elif answer in ("no", "n"):
            fly = False
            break
        print("\tPlease answer yes or no.")
    bird = Bird(b_name, fly)
    bird.eat()
    bird.note()

    wait_for_enter()


# ======================================================================
#  Pillar 4: POLYMORPHISM  -  Area Calculator
# ======================================================================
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


def run_polymorphism():
    pillar_banner(4, "Polymorphism", "AREA CALCULATOR")

    print("\n\t** Circle **")
    radius = get_positive("\t Radius: ")
    print("\n\t** Square **")
    side = get_positive("\t Side: ")
    print("\n\t** Triangle **")
    base = get_positive("\t Base: ")
    height = get_positive("\t Height: ")

    shapes = [Circle(radius), Square(side), Triangle(base, height)]

    print("\n\t Computing the area of each shape!\n")
    for shape in shapes:
        print(f"\t\t {type(shape).__name__} area: {shape.area():,.2f}")

    wait_for_enter()


# ======================================================================
#  Main program
# ======================================================================
if __name__ == "__main__":

    while True:
        show_main_menu()
        choice = input(INDENT + "Choose an option (1-5): ").strip()

        if choice == "1":
            run_encapsulation()
        elif choice == "2":
            run_abstraction()
        elif choice == "3":
            run_inheritance()
        elif choice == "4":
            run_polymorphism()
        elif choice == "5":
            print("\n" + INDENT + "Goodbye!\n")
            break
        else:
            print("\n" + INDENT + "Invalid option. Please choose 1 to 5 only.")
            input(INDENT + "Press Enter to try again...")