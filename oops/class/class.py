class car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def describe(self):
        print(self.color, self.brand)

car1 = car("Toyota", "Red")
car2 = car("Honda", "Blue")
car1.describe()
car2.describe()
print(car1.brand)
print(car2.brand)
print(car1.color)
print(car2.color)
