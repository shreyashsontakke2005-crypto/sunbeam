# Q6. Write a program to count how many even numbers are present in a list.

list1=[1,2,3,4,5,6,7,8,9,11,12,14,4,5]
count=0
for i in range(0,len(list1)):
    if(list1[i]%2==0):
        count=count+1
print(f"Number of even elements : {count}",)