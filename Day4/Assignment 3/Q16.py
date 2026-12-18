#Q16. Write a function that takes a list of numbers and returns the sum of all even numbers.

def list(numbers):
    total=0
    for num in numbers:
        if num%2==0:
            total +=num
    return total

list1=[1,2,3,4,5,6,12,11,22,56]
res=list(list1)
print(f"List of numbers : {res}")