# Q17.Create a class Item with name and price.
# Create a class Cart that contains multiple items.
# Add a method to calculate total price.

class Item:
    def __init__(self,name:str,price:int):
        self.Name=name
        self.Price=price


class Cart:
    def __init__(self):
        self.items=[]

    def add_item(self,item):
        self.items.append(item)

    def calculate_taotal(self):
        total=0
        for item in self.items:
            total+=item.Price
        return total

    def Display_Cart(self):
        print("Cart details : ")
        for item in self.items:
            print("Item : ",item.Name,"Price : ",item.Price)
        print("Total price : ",self.calculate_taotal())

s1=Item("laptop",100000)
s2=Item("Mouse",2000)
s3=Item("Keyboard",2000)
s4=Item("Speaker",3000)

cart=Cart()

cart.add_item(s1)
cart.add_item(s2)
cart.add_item(s3)
cart.add_item(s4)

cart.Display_Cart()