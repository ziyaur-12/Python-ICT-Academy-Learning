# base class
class Animal:
    def speak(self):
        print("Animal speaks")

# derived class
class Dog(Animal):
    def bark(self):
        print("Dog barks")

# derived class
class Cat(Animal):
    def meow(self):
        print("Cat meows")

# Create objects of Dog and Cat classes
d = Dog()
c = Cat()

d.speak()  # Inherited from Animal
d.bark()   # Defined in Dog

c.speak()  # Inherited from Animal
c.meow()   # Defined in Cat