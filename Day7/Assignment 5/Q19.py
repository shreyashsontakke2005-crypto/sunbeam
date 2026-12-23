# Q19.From a list of strings, use filter() to select strings longer than 3 characters, then use map() to convert
# them to uppercase.

name=["vicky","rahul","vinod","yash","ram"]

lengths=lambda x:len(x)>3
length_3=list(filter(lengths,name))

upper=lambda names:names.upper()
string_no=list(map(upper,length_3))

print(f"list of names : {name}")
print(f"list of names with length greater than 3 : {length_3}")
print(f"list of names with length greater than 3 in upper case : {string_no}")