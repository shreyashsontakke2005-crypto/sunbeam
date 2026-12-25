# Q11.Create a class Engine with attribute power.Create a class Car that has an Engine object.Display car and engine
#  details

class Engine:
    def __init__(self,power:int):
        self.Power=power

    def print_engine_details(self):
        print(f"Power : {self.Power} HP")

class Car:
    def __init__(self,Brand:str,Model:str,E1:Engine):
        self.brand=Brand
        self.modle=Model
        self.engine=E1

    def print_car_details(self):
        print(f"Car brand : {self.brand}")
        print(f"Car model : {self.modle}")
        self.engine.print_engine_details()

e1=Engine(400)
c1=Car("Toyota","Innova crysta",e1)
c1.print_car_details()