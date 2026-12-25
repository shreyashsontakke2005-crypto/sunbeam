# Q8.Create a class Temperature with a Celsius value.Add a method to convert it to Fahrenheit.

class temperature:
    def __init__(self,celsius:float):
        self.cel=celsius

    def print_fahrenheit(self):
        print(f"Temperature in celsius : {self.cel}")
        return (self.cel*9/5)+32

t1=temperature(37)
print(f"Temperature in fahrenheit : {t1.print_fahrenheit()}")