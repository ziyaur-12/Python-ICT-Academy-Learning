# create object "tarzan" of human class and display it's info using display_info() function
class human:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
tarzan = human("Tarzan", 25)
tarzan.display_info()
