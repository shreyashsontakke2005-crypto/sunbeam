# Q16.Use filter() to remove empty strings from a list.

name=["vicky","","vinod","yash",""]

empty=list(filter(None,name))

print(f"list of names : {name}")
print(f"Removed empty strings from a list. : {empty}")