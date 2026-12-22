# 7.Create a set containing the squares of numbers from 1 to 10.

def square():
    n={1,2,3,4,5,6,7,8,9,10}
    print("Numbers-",n)
    square=set()
    for i in n:
        square=i*i
        print("square of ",i,":",square)
square()