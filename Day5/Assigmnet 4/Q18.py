# Q18. Write a program to remove duplicate elements from a list.

list1=[1,2,1,2,4,3,3,2,1,6,7,8,9]
list2=[]
print(f"list :{list1}")
print("_"*100)
for n in list1:
    if n not in list2:
        list2.append(n)
print(f"Duplicate elements removed from list : {list2}")
