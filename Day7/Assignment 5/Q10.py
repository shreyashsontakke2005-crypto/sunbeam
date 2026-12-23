# Q10.Given a list of prices, use map() to apply a 10% discount to each price.

prices=[1000,2000,3000,4000,5000]

dis=lambda price:price*0.10
discount=list(map(dis,prices))

print(f"list of prices : {prices}")
print(f"10% discount to each price : {discount}")