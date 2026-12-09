class Animal:
    def __init__(self, name):
        self.name = name
    def eat(self):
        print(f"{self.name} is eating.")

class Dog(Animal):
    def bark(self):
        print(f"{self.name} is barking.")

d = Dog("Buddy")
d.eat() # inherited method from Animal class
d.bark() # method from Dog class