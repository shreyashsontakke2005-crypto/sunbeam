# Q4.Create a class Circle with radius.Add a method to calculate the area.

class circle:
    def __init__(self,radius:float):
        self.Radius=radius

    def print_area_of_circle(self):
        print(f"Radius of Circle : {self.Radius}")
        return 3.142*self.Radius*self.Radius
a1=circle(10)
print("Area of Circle : ",a1.print_area_of_circle())