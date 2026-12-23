# Q5.Use map() to find the length of each string in a list of names

name=["Vicky","Rahul","Vinod","Yash","Ram"]

length=list(map(len,name))

print(f"list of names : {name}")
print(f"Length of each string : {length}")