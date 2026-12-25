# Q1.Create a class Person with attributes: name and age.
# Create an object and print its details.

class person:
    def __init__(self,name:str,age:int):
        self.Name=name
        self.Age=age

    def print_details(self):
        print(f"Name : {self.Name}")
        print(f"Age : {self.Age}")

p1=person("Shreyash",21)
p1.print_details()