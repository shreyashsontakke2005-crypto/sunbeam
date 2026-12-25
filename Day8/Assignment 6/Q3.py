# Q3.Create a class Rectangle with length and width.
# Add a method to calculate and return the area.

class rectangle:
    def __init__(self,Length:int,Width:int):
        self.length=Length
        self.width=Width

    def print_area_of_rectangle(self):
        print(f"Length of rectangle : {self.length}")
        print(f"Width of rectangle : {self.width}")
        return self.length*self.width
a1=rectangle(10,20)
print(f"Area of rectangle : ",a1.print_area_of_rectangle())

