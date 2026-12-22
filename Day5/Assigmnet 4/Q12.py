# Q12. Write a program to create a new list containing only numbers greater than 10.

list1=[11,24,31,4,35,6,71,8,9,11,12,14,4,5]
greater=[]
for i in range(0,len(list1)):
    if(list1[i]>10):
        greater.append(list1[i])
print(f"Number of even elements in new list : {greater}")