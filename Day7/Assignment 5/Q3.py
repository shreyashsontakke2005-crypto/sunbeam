# Q3.Use map() to multiply each element of a list by 10.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

no=lambda num:num*10
mul=list(map(no,numbers))

print(f"list of numbers : {numbers}")
print(f"Numbers multiply by 10 : {mul}")