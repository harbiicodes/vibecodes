from abc import ABC, abstractmethod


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


if __name__ == "__main__":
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
        elif choice == "1":
            name = input("\tEnter the animal's name: ").strip()
            animal = Dog(name)
            print(f"\n\tYou selected: {type(animal).__name__}")
            animal.sound()
        elif choice == "2":
            name = input("\tEnter the animal's name: ").strip()
            animal = Cat(name)
            print(f"\n\tYou selected: {type(animal).__name__}")
            animal.sound()
        elif choice == "3":
            name = input("\tEnter the animal's name: ").strip()
            animal = Cow(name)
            print(f"\n\tYou selected: {type(animal).__name__}")
            animal.sound()
        else:
            print("\n\tInvalid choice. Please try again.")