class Animal:
    def speak(self):
        print("Animal can speak") 

class Mammal(Animal):
    def walk(self):
        print("Mammal can walk")

class Dog(Mammal):
    def bark(self):
        print("Dog can bark")

# Create an object of Dog class
d = Dog()
d.speak()  # Inherited from Animal
d.walk()   # Inherited from Mammal
d.bark()   # Defined in Dog