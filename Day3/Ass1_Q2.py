#2] Write a Python Program to Convert Celsius To Fahrenheit vice versa.

celsius=float(input("Enter the value of temperature in celcius :"))
fahrenheit = (celsius * 1.8) + 32
print("The fahrenheit value of temperature is :",fahrenheit)
celsius = (fahrenheit-32)/1.8
print("The celcius value of temperature is :",celsius)
