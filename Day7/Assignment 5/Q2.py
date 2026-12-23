# Q2.Use map() to convert a list of integers into a list of strings.

integers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

string_no=list(map(str,integers))

print(f"list of integers : {integers}")
print(f"list of integers converted into list of strings : {string_no}")
