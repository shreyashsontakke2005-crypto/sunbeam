# Q15.Use filter() to extract positive numbers from a list.
numbers=[-12,3,-4,44,-56,79,-30,50,60,80,89]

pos=lambda num:num>0
positive=list(filter(pos,numbers))

print(f"list of numbers : {numbers}")
print(f"Positive numbers from a list : {positive}")

