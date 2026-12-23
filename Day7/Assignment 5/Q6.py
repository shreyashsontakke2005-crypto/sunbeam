# Q6.Given two lists of numbers, use map() to create a new list containing the sum of corresponding elements

list1=[1,2,3,4,5]
list2=[1,2,3,4,5]

new_list=lambda x,y:(x+y)
sum_of_el=list(map(new_list,list1,list2))

print(f"list 1 : {list1}")
print(f"list 2 : {list2}")
print(f"Sum of list of corresponding elements : {sum_of_el}")