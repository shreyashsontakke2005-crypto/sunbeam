#Q10. Write a function that takes three sides of a triangle and returns whether the triangle is valid.

def triangle(s1,s2,s3):
    if s1+s2>s3 and s1+s3>s2 and s2+s3>s1:
        return "Trianlge is Valid."
    else:
        return "Trianlge is not Valid."
s1=int(input("Enter side 1 : "))
s2=int(input("Enter side 2 : "))
s3=int(input("Enter side 3 : "))
res=triangle(s1,s2,s3)
print(res)
