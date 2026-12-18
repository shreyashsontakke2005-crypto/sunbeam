#Q1. Write a function show_details() that accepts name, age, and city as arguments.
#Display all details.
#If age is less than 18, print "Minor".
#If age is between 18 and 59, print "Adult".
#If age is 60 or above, print "Senior Citizen".
#Convert the city name to uppercase before displaying it.

def show_details(name,age,city):
    (print("Enter name :",name))
    (print("Enter age :",age))
    (print("Enter city :",city.upper()))
    if age<18:
        print("Minor")
    elif age<=59:
        print("Adult")
    else:
        print("Citizen")
name=str(input("Enter name :"))
age=int(input("Enter age :"))
city=str(input("Enter city :"))
show_details(name,age,city)