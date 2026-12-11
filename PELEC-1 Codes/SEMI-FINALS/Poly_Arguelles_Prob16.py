class Dog:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"\t\t {self.name} says: WOOF! WOOF!"

class Cat:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"\t\t {self.name} says: MEOW! MEOW! MEOW! MEOW!"

class Duck:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"\t\t {self.name} says: QUACK! QUACK! QUACK! QUACK! QUACK!"

def speak(animal):
    print(animal.speak())

if __name__ == "__main__":
    print("\n\t OOP Pillar #4 POLYMORPHISM")
    print("\tWhat are the names of your Pets?")
    dog_name = input("\t Dog: ").strip()
    cat_name = input("\t Cat: ").strip()
    duck_name = input("\t Duck: ").strip()

    animals = [ Dog(dog_name), Cat(cat_name), Duck(duck_name) ]

    print("\n\t When I arrived home, My Pets")
    print("\t Greet me with their beautiful voices!\n")
    for animal in animals:
        speak(animal)
    print("\n\n\n\n")