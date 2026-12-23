# Q12.Use filter() to create a list of odd numbers from a given list.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

odd=lambda odd_no:odd_no%2!=0
odd_no=list(filter(odd,numbers))

print(f"list of numbers : {numbers}")
print(f"List of odd numbers : {odd_no}")