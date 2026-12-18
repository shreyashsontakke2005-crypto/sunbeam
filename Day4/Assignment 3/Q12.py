#Q12. Write a function that takes a number and returns its factorial.

def fact(num):
    factorial=1
    for i in range(1,num+1):
        factorial=factorial*i
    return factorial
num=int(input("Enter the number : "))
print(f"factorial of number is : {fact(num)}")