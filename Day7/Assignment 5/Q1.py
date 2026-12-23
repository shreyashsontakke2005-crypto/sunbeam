# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Q1.Use map() to create a new list containing the square of each number from a given list.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

sq=lambda sq_no:sq_no**2
square=list(map(sq,numbers))

print(f"list of numbers : {numbers}")
print(f"Square of numbers : {square}")