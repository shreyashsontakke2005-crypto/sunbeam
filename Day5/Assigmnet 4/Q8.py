# Q8. Write a program to count positive and negative numbers in a list.

list1=[-1,2,3,4,5,-6,-7,8,9,11,-12,14,-4,5,0]
count1=0
count2=0
for i in range(0,len(list1)):
    if(list1[i]>0):
        count1=count1+1
    elif(list1[i]<0):
        count2=count2+1
print(f"Number of positive elements : {count1}")
print(f"Number of negative elements : {count2}")