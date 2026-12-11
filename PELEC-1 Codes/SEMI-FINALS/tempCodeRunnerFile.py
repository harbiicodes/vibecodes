from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def sound(self): pass


class Dog(Animal):
    def sound(self):
        print(f"\n\t{self.name} the Dog says: WOOF! WOOF!")

class Cat(Animal):
    def sound(self):
        print(f"\n\t{self.name} the Cat says: MEOW! MEOW!")

class Cow(Animal):
    def sound(self):
        print(f"\n\t{self.name} the Cow says: MOO! MOO!")


if __name__ == "__main__":

    menu = {
        "1": Dog,
        "2": Cat,
        "3": Cow
    }

    while True:
        print("\n\tOOP Pillar #2 ABSTRACTION")
        print("\n\tANIMAL SOUND MENU")
        print("\n\t1. Dog")
        print("\n\t2. Cat")
        print("\n\t3. Cow")
        print("\n\t0. Exit")
        choice = input("\tSelect an Animal: ").strip()

        if choice == "0":
            print("\n\tGoodbye!")
            break

        animal_class = menu.get(choice)

        if animal_class is None:
            print("\n\tInvalid choice. Please try again.")
            continue

        name = input("\tEnter the animal's name: ").strip()
        animal = animal_class(name)
        print(f"\n\tYou selected: {type(animal).__name__}")
        animal.sound()
