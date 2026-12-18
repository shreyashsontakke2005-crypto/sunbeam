#Q11. Write a function that takes a number n and returns the sum of numbers from 1 to n.

def sum(n):
    sum=0
    for i in range(1,n+1):
        sum=sum+i
    return sum
n=int(input("Enter the number : "))
print(f"sum of numbers are : {sum(n)}")