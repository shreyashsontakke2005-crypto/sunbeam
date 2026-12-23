# Q14.Given a list of strings, use filter() to keep only strings with length greater than 4.

name=["vicky","rahul","vinod","yash","ram"]

lengths=lambda x:len(x)>4
length_4=list(filter(lengths,name))

print(f"list of names : {name}")
print(f"list of names with length greater than 4 : {length_4}")