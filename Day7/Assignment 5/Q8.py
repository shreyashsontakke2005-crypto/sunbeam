# Q8.Use map() to add 5 to every element in a list.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

no=lambda num:num+5
add=list(map(no,numbers))

print(f"list of numbers : {numbers}")
print(f"5 added to every element in a list : {add}")