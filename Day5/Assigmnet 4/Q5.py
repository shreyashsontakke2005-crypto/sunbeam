# Q5. Write a program to find the smallest element in a list without using min().

list1=[11,24,90,1]
smallest=list1[0]
for num in list1:
    if num<smallest:
        smallest=num
print("smallest element in list : ",smallest)