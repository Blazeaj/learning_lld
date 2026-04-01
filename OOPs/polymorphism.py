#Method Overloading
#compile time polymorphism
#Method Overloading is a feature that allows a class to have multiple methods with the same name but different parameters.
class MathOperations:
    def add(self, a, b, c=0):
        return a + b + c

math = MathOperations()
print("Sum (2 numbers):", math.add(5, 10))
print("Sum (3 numbers):", math.add(5, 10, 15))

#Method Overriding
#runtime polymorphism
#Method Overriding is a feature that allows a subclass to provide a specific implementation of a method that is already defined in its parent class.

class Animal:
    def make_sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def make_sound(self):
        print("Dog barks")

class Cat(Animal):
    def make_sound(self):
        print("Cat meows")

# Demonstrating runtime polymorphism
animals = [Dog(), Cat()]
for animal in animals:
    animal.make_sound()
