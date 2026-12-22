# Q11. Write a program to create a new list containing only even numbers from an existing list.

list1=[1,2,3,4,5,6,7,8,9,11,12,14,4,5]
even_list=[]
for i in range(0,len(list1)):
    if(list1[i]%2==0):
        even_list.append(list1[i])
print(f"Number of even elements in new list : {even_list}")