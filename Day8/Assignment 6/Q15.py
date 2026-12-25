# Q15.Create a class Teacher with name.Create a class Course that is associated with a Teacher.
# Display course and teacher details.

class Teacher:
    def __init__(self,name:str,degree:str):
        self.Degree=degree
        self.Name=name

    def print_teacher_details(self):
        print(f"Teacher name : {self.Name}")
        print(f"Degree : {self.Degree}")


class Course:
    def __init__(self,course:str,T1:Teacher):
        self.Course=course
        self.teacher=T1

    def print_course_details(self):

        print(f"Course name : {self.Course}")
        self.teacher.print_teacher_details()

t1=Teacher("Ravi","M.tech")
c1=Course("DAC",t1)
c1.print_course_details()