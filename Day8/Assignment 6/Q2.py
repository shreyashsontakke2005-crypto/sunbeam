# Q2.Create a class Car with attributes: brand and model.
# Add a method to display car details.

class Car:
    def __init__(self,Brand:str,Model:str):
        self.brand=Brand
        self.modle=Model

    def print_car_details(self):
        print(f"Car brand : {self.brand}")
        print(f"Car model : {self.modle}")
c1=Car("Toyota","Innova crysta")
c1.print_car_details()