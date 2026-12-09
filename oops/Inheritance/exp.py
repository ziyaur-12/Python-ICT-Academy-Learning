#basic inheritance example
class Parent:
    def func1(self):
        print("This function is in parent class.")

class Child(Parent):
    def func2(self):
        print("This function is in child class.")

# Create objects
parent = Parent()
child = Child()

# Call functions
parent.func1()
child.func1()
child.func2()