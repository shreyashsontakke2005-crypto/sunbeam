# 10.Create a tuple of 15 numbers and display only the even numbers.

numbers=(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15)

print(f"Numbers : {numbers}")
even_no=set()
for num in numbers:
    if num%2==0:
        even_no.add(num)
print(f"Even numbers : {even_no}")
