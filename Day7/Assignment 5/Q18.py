# Q18.From a list of numbers, use filter() to select even numbers, then use map() to square them.

list1=[5,2,4,50,15,30,22,44,55]

even=lambda num:num%2==0
even_no=list(filter(even,list1))

sq=lambda num:num**2
ev=list(map(sq,even_no))

print(f"List of numbers : {list1}")
print(f"List of even numbers : {even_no}")
print(f"List of even numbers squares : {ev}")