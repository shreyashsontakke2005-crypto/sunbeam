# Q17.Given a list of numbers, use filter() to keep only multiples of 5.

list1=[5,2,4,50,15,30,22,44,55]

mul_5=lambda num:num%5==0
multiple_5=list(filter(mul_5,list1))

print(f"List of numbers : {list1}")
print(f"List of multiple of 5 : {multiple_5}")