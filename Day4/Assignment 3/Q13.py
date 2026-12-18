#Q13. Write a function that takes a number and returns the count of digits in the number.

def count_digit(num):
    num=abs(num)
    count=0
    if num==0:
        return 1
    while num>0:
        count +=1
        num//=10
    return count
num=int(input("Enetr number : "))
print(f"Number of digits : {count_digit(num)}")