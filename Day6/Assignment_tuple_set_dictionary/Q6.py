# 6.Create a set of even numbers from 1 to 20 using a loop.

def fun1():
    set1={1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20}
    print(f"Set of numbers from 1 to 20 : {set1}")
    print("-"*100)
    even=set()
    for i in set1:
      if i%2==0:
         even.add(i)
    print(f"Set of even numbers from 1 to 20 : {even}")
fun1()