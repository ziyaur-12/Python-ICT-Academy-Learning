class Flyer:
    def fly(self):
        print("Flying high in the sky!")

class Swimmer:
    def swim(self):
        print("Swimming in the water!")

class Duck(Flyer, Swimmer): # Duck inherits from both Flyer and Swimmer
    pass

d =  Duck()
d.fly()  # Inherited from Flyer
d.swim() # Inherited from Swimmer