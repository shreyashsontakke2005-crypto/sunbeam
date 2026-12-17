#8] Write a program that prompts the user to input number of calls and calculate the monthly
#telephone bills as per the following rule:
#Minimum Rs. 200 for up to 100 calls.
#Plus Rs. 0.60 per call for next 50 calls.
#Plus Rs. 0.50 per call for next 50 calls.
#Plus Rs. 0.40 per call for any call beyond 200 calls

call=float(input("Enter the number of call :"))
if call==100:
    print("Your bill is : Rs.200")
elif call<=150:
    print("Your bill is : Rs.",200+(call-100)*0.60)
elif call<=200:
    print("Your bill is : Rs.",200+(call-150)*0.50 + (50*0.60))
else:
    print("Your bill is : Rs.",200+(call-200)*0.40 + (50*0.60)+(50*0.50))