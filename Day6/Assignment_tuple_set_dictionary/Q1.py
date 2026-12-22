# 1. Student Information
# • Create a dictionary containing a student's name, age, roll number, and marks.
# • Display all the details.
# • Update the student's marks.
# • Add a new key called grade.

def display(student):
    print("Student details.")
    for key,value in student.items():
        print(key,":",value)

def update_marks(student):
    student["marks"]=90

def add_grade(student):
    student["grade"]="A"

student={
    "name":"Shreyash",
    "age":21,
    "roll_no":50,
    "marks":85
}
display(student)
update_marks(student)
add_grade(student)

print("_"*80)


print("Updated Details : ")
display(student)
