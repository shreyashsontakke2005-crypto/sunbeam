#Q3. Write a function student_result(name, marks) that accepts student name and marks and
#prints whether the student has passed. Consider marks ≥ 40 as passing.

def student_result(name,marks):
    print(f"Enter name : {name}")
    if marks>=40:
        print("Passed !")
    else:
        print("Failed !")
name=input("Enter the name : ")
marks=int(input("Enter the marks : "))

student_result(name,marks)
