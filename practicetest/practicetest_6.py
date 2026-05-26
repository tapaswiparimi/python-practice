'''
class Car:
    def drive(self):
        print("Car is moving.")
car1 = Car()       
car1.drive()

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
p = Person("John Doe", 45)
print(p.name, p.age)'''

class Animal:
    def sound(self):
        print("Some sound")
class Dog:
    def sound(self):
        print("Bark!")
d = Dog()
d.sound()
