#Q11.Use filter() to create a list of even numbers from a given list.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even=lambda ev_no:ev_no%2==0
even_no=list(filter(even,numbers))

print(f"list of numbers : {numbers}")
print(f"List of even numbers : {even_no}")