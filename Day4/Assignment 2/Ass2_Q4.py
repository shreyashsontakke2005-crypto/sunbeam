#Q4. Employee Salary Calculator
#Write a function calculate_salary() without any parameters.
#Inside the function:
#Store basic salary, HRA, and DA in variables.
#Calculate:
#HRA = 20% of basic salary
#DA = 10% of basic salary
#Gross Salary = Basic + HRA + DA
#If gross salary is greater than ₹50,000, calculate a bonus of 5%.
#Otherwise, bonus is 2%.
#Print the basic salary, gross salary, bonus, and final salary

def calculate_salary():
    basic=float(input("Enter the basic salary : "))
    HRA=basic * 0.20
    DA=basic * 0.10
    Gross_salary=basic+HRA+DA
    if Gross_salary >50000:
        bonus=Gross_salary*0.05
    else:
        bonus=Gross_salary*0.02
    final_salary=Gross_salary+bonus
    
    print(f"Basic salary : {basic}")
    print(f"Gross salary : {Gross_salary}")
    print(f"Bonus : {bonus}")
    print(f"final salary : {final_salary}")
calculate_salary()