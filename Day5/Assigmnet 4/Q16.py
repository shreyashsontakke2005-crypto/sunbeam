# Q16. Write a program to find common elements between two lists.

list1=[1,2,3,4,4,5,6,7]
list2=[1,12,32,11,4,5,6,17]
list3=[]
print(f"list = {list1}")
print(f"list = {list2}")
print("_"*100)
for i in list1:
    if i in list2:
        list3.append(i)
print(f"Common element in list : {list3}")
