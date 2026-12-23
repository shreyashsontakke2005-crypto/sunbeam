# Q7.Use map() to convert a list of strings to uppercase.

name=["vicky","rahul","vinod","yash","ram"]

upper=lambda names:names.upper()
string_no=list(map(upper,name))

print(f"list of names : {name}")
print(f"Strings in upper case : {string_no}")

