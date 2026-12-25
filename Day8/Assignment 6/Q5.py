# Q5.Create a class Student with name and marks.Add a method to display student details.

class Student:
    def __init__(self,name:str,marks:int):
        self.Name=name
        self.Marks=marks

    def print_student_details(self):
        print(f"Name of student : {self.Name}")
        print(f"Marks : {self.Marks}")

s1=Student("Shreyash",50)
s1.print_student_details()