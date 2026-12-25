# Q6.Create a class Calculator with methods:
# add(a, b)
# subtract(a, b)
# multiply(a, b)
# divide(a, b)

class Calculator:
    def __init__(self,a:int,b:int):
        self.num1=a
        self.num2=b

    def addition_fun(self):
        print(f"num1 : {self.num1}")
        print(f"num2 : {self.num2}")
        return self.num1+self.num2

    def subtraction_fun(self):
        return self.num1-self.num2

    def multiplication_fun(self):
        return self.num1*self.num2

    def division_fun(self):
        if self.num1>self.num2:
            return self.num1/self.num2
        else:
            return self.num2/self.num1
a1=Calculator(10,20)
print("Addition : ",a1.addition_fun())
print("Subtraction : ",a1.subtraction_fun())
print("Multiplication : ",a1.multiplication_fun())
print("Division : ",a1.division_fun())
