#Q7. Write a function that takes a year as input and returns whether it is a leap year.

def year(yr):
    if yr%4==0 and yr%100!=0 or yr%100==0:
        return "Year is leap"
    else:
        return "Year is not leap"
yr=int(input("Enetr Year : "))
res=year(yr)
print(res)