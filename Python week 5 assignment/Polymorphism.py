class Animal:
    def move(self):
        print("The animal moves around.")

class Dog(Animal):
    def move(self):
        print("The dog runs.")

class Bird(Animal):
    def move(self):
        print("The bird flies.")

class Vehicle:
    def move(self):
        print("The vehicle moves forward.")

class Car(Vehicle):
    def move(self):
        print("🚗 The car drives on the road.")

class Plane(Vehicle):
    def move(self):
        print("The plane flies in the air.")


# Demonstration of polymorphism
objects = [Dog(), Bird(), Car(), Plane()]

for obj in objects:
    obj.move()
