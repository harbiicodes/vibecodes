class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"\n\t{self.name} is eating.")


class Mammal(Animal):
    def __init__(self, name, fur_color):
        super().__init__(name)
        self.fur_color = fur_color

    def note(self):
        print(f"\tNote: {self.name} is a warm-blooded {self.fur_color}")


class Bird(Animal):
    def __init__(self, name, can_fly):
        super().__init__(name)
        self.can_fly = can_fly

    def note(self):
        if self.can_fly:
            print(f"\tNote: {self.name} can fly")
        else:
            print(f"\tNote: {self.name} cannot fly")


if __name__ == "__main__":

    print("\n\t OOP Pillar #3 INHERITANCE")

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
    print("\n\n")
