#3] Write a program to accept a 4 digit number and
# a. Display face value of each decimal digit
# b. Display place value of each decimal digit
# c. Display no in reverse order by changing decimal place values.

n1=int(input("Enter four digit number :"))
a=n1//1000
b=(n1//100)%10
c=(n1//10)%10
d=n1%10
print("face values :",a,b,c,d)
print("Place Values :",a*1000+b*100+c*10+d)
reverse = d*1000+c*100+b*10+a
print("Display reverse number : ", reverse)
