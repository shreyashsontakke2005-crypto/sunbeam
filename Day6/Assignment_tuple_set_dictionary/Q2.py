# 2. Product Inventory
# • Create a dictionary containing product names and quantities.
# • Allow the user to purchase products.
# • Reduce the available quantity.
# • Display products that are out of stock.

def purchase(product,name,quantity):
    if name in product:
        if product[name]>=quantity:
            product[name]>=quantity
            print("purchase successful.")
        else:
            ("Not enough stock!")
    else:
        ("Product no found")

def out_of_stock(product):
    print("Out of stock products : ")
    for name,qty in product.items():
        if qty==0:
            print(name)

product={
    "Pen":10,
    "Book":5,
    "Pencil":0
}
purchase(product,"Pen",2)
print(f"Available Products : {product}")
out_of_stock(product)