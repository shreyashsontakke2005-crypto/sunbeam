# Q14.Create a class Battery with capacity.Create a class Mobile that contains a Battery object.
# Display mobile and battery details.

class Battery:
    def __init__(self,Capacity:int):
        self.capacity=Capacity

    def print_battery_details(self):
        print(f"Battery Capacity : {self.capacity}mh")


class Mobile:
    def __init__(self,model:str,company:str,B1:Battery):
        self.Model=model
        self.Company=company
        self.battery=B1

    def print_mobile_details(self):

        print(f"Model : {self.Model}")
        print(f"Company : {self.Company}")
        self.battery.print_battery_details()

b1=Battery(4800)
m1=Mobile("Smasung S26","Samsung",b1)
m1.print_mobile_details()