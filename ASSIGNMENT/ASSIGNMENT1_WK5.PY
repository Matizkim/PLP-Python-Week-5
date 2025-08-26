'''
Assignment 1: Design Your Own Class! 🏗️
Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
Add attributes and methods to bring the class to life!
Use constructors to initialize each object with unique values.
Add an inheritance layer to explore polymorphism or encapsulation.
Activity 2: Polymorphism Challenge! 🎭

Create a program that includes animals or vehicles with the same action (like move()). However, make each class define move() differently (for example, Car.move() prints "Driving" 🚗, while Plane.move() prints "Flying" ✈️).
'''


class Pet:
    def __init__(self, name, age, species):
        self.name = name
        self.age = age
        self.species = species

    def introduce(self):
        print(f"My name is {self.name}, I am a {self.age} year old {self.species}.")

    def speak(self):
        print("I make a sound!")

# Inheritance: Dog inherits from Pet
class Dog(Pet):
    def __init__(self, name, age, breed):
        super().__init__(name, age, species="Dog")
        self.breed = breed

    # Polymorphism: override speak
    def speak(self):
        print(f"{self.name} says: Woof!")

# Inheritance: Cat inherits from Pet
class Cat(Pet):
    def __init__(self, name, age, color):
        super().__init__(name, age, species="Cat")
        self.color = color

    # Polymorphism: override speak
    def speak(self):
        print(f"{self.name} says: Meow!")

# Example usage
pet1 = Dog("Rex", 5, "German Shepherd")
pet2 = Cat("Whiskers", 3, "Tabby")

pet1.introduce()
pet1.speak()

pet2.introduce()
pet2.speak()
