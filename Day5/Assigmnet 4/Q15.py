# Q15. Write a program to remove all occurrences of a given element from a list.

list1=[1,2,3,4,4,5,6,7]
print(f"list = {list1}")
n=int(input("Enter element to remove : "))
while n in list1:
    list1.remove(n)
print(f"Removed element list : {list1}")
