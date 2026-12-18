#Q20. Write a function that takes two numbers and an operator (+, -, *, /) and returns the
#calculated result.

def operator(n1,n2,opr):
    if opr =='+':
        return n1+n2
    elif opr =='-':
        return n1-n2
    elif opr =='*':
        return n1*n2
    else:
        if n1>n2:
            return n1/n2
        else:
            return n2/n1
n1=int(input("Enter number 1: "))
n2=int(input("Enter number 2: "))
opr=input("Enter operators like (+,-,*,/) : ")
print(n1,"",opr,"",n2,"=",operator(n1,n2,opr))