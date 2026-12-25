# Q13.Create a class Address with city and state.Create a class Person that has an Address object.
# Display person and address details.

class Address:
    def __init__(self,city:str,state:str):
        self.City=city
        self.State=state

    def print_C_S_details(self):
        print(f"City : {self.City}")
        print(f"State : {self.State}")


class Person:
    def __init__(self,name:str,age:int,A1:Address):
        self.Name=name
        self.Age=age
        self.address=A1

    def print_person_details(self):
        print("--Person Details--")
        print(f"Person name : {self.Name}")
        print(f"Persons age : {self.Age}")
        self.address.print_C_S_details()

a1=Address("Ichalkaranji","Mahashtra")
p1=Person("Shreyash",21,a1)
p1.print_person_details()