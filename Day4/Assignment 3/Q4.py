#Q4. Write a function that takes the length and width of a rectangle and returns its area.

def len_wd(l,w):
    area=l*w
    return area
l=float(input("Enter length : "))
w=float(input("Enter width : "))
Area=len_wd(l,w)
print(f"Area of rectangle is : {Area}")
