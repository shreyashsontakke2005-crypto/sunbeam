# Q4. Write a program to find the largest element in a list without using max().

list1=[11,24,90,1]
largest=list1[0]
for num in list1:
    if num>largest:
        largest=num
print("largest element in list : ",largest)