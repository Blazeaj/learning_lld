class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} is speaking")

class Dog(Animal):
    def eat(self):
        print(f"{self.name} says Woof and eating!")

class Cat(Animal):
    def eat(self):
        print(f"{self.name} says Meow and eating!")


dog=Dog("Buddy")
dog.speak()
dog.eat()

cat=Cat("Pussy")
cat.speak()
cat.eat()


class Pets:
    def __init__(self):
        print("Animal Constructor")

    def make_sound(self):
        print("Animal makes a sound")

class Dogs(Pets):
    def __init__(self):
        super().__init__()  # Calls the parent class constructor
        print("Dog Constructor")

    def make_sound(self):
        super().make_sound()  # Calls parent method
        print("Dog barks")

my_dog = Dogs()
my_dog.make_sound()