print("9. Constructor")

class student:
    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        self.address = address
        
    def display(self):
        print(f"name : {self.name} and age : {self.age} and address : {self.address}")

s1 = student("ishank", 20, "jaipur")
s1.display()

