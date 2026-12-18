#Q9. Write a function that takes age as input and returns whether the person is eligible to vote.

def voting(age):
    if age>=18:
        return "You are eligible for vote"
    else:
        return "You are not eligible for vote"
age=int(input("Enter your age : "))
res=voting(age)
print(res)