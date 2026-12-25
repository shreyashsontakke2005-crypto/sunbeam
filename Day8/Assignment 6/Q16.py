# Q16.Create a class Student with name.
# Create a class Classroom that stores a list of students.
# Add a method to display all student names.

class Student:
    def __init__(self,name:str):
        self.Name=name

    def print_student_details(self):
        print(f"List of Students : {self.Name}")

class Classroom:
    def __init__(self,classroom:str):
        self.classroom=classroom

    def print_classroom_details(self):
        for s in self.classroom:
            print(s.Name)

s1=Student("Shreyash")
s2=Student("Ankesh")
s3=Student("Manthan")
s4=Student("Raiyan")

classroom=[s1,s2,s3,s4]
c1=Classroom(classroom)
c1.print_classroom_details()