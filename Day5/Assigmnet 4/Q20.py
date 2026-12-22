# Q20. Write a program to find the second largest element in a list.

list1=[11,22,33,12,45,50]
largest=list1[0]
for i in list1:
    if i>largest:
        largest=i
second=None
for i in list1:
    if i<largest:
        if second is None or i>second:
            second=i
if second is not None:
    print(f"Second largest {second}")
else:
    print("Second largest is not exist.")