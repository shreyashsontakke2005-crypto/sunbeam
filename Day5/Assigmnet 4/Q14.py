# Q14. Write a program to copy elements from one list to another using a loop.

list1=[10,11,12,13,14]
print(f"list = {list1}")
copied_list=[]
for i in list1:
    copied_list.append(i)
print(f"Copied list : {copied_list}")