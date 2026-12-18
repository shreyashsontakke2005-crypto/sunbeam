#Q3. Write a function that takes a number and returns its square and cube.

def square_cube(num):
    square=num**2
    cube=num**3
    return square,cube
num=int(input("Enter number : "))
s,c=square_cube(num)
print(f"square is : {s}")
print(f"cube is : {c}")