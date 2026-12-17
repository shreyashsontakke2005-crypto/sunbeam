#5] Write a Python function to find the maximum of three numbers.

def max(): 
    n1=int(input("Enter numbers 1 :"))
    n2=int(input("Enter numbers 2 :"))
    n3=int(input("Enter numbers 3 :"))
    if n1>=n2 and n1>=n3:
     print(f"n1 is maximum {n1}")
    elif n2>=n1 and n2>=n3:
     print(f"n2 is maximum {n2}")
    else :
     print(f"n3 is maximum {n3}")
max()