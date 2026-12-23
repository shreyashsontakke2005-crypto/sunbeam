# Q9.Use map() to calculate the cube of each number in a list.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

no=lambda num:num**3
cube=list(map(no,numbers))

print(f"list of numbers : {numbers}")
print(f"Cube of each number in a list. : {cube}")
