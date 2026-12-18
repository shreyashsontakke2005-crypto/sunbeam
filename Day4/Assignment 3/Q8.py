#Q8. Write a function that takes marks as input and returns the grade:
#A for marks >= 90
#B for marks >= 75
#C for marks >= 50
#F otherwise

def marks_grade(marks):
    if marks>=90:
        return "Your grade is A"
    elif marks>=75:
        return "Your grade is B"
    elif marks>=50:
        return "Your grade is C"
    else:
        return "Your grade is F"
marks=int(input("Enter marks : "))
res=marks_grade(marks)
print(res)