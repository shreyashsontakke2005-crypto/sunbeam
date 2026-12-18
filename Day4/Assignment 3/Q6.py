#Q6. Write a function that takes a number and returns:
#"Positive" if the number is positive
#"Negative" if the number is negative
#"Zero" if the number is zero

def pos_neg_z(num):
    if num>0:
        return "Number is positive"
    elif num<0:
        return "Number is Negative"
    else:
        return "Number is Zero"
num=int(input(f"Enter the number : "))
res=pos_neg_z(num)
print(res)