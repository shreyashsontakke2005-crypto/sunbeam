# Q4.Given a list of temperatures in Celsius, use map() to convert them to Fahrenheit.
# Formula: F = (C × 9/5) + 32

temperature = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

cel=lambda temp : (temp* 9/5) + 32
fahr=list(map(cel,temperature))

print(f"Temprature in celsius : {temperature}")
print(f"Temprature converted into fahrenheit : {fahr}")