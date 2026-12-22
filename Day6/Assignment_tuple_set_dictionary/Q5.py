# 5. Create a set of fruits. Add three new fruits and remove two existing fruits.
def fun1():
  fruit={"Apple","Banana","Jamun"}
  print(f"Before adding new fruits : {fruit}")
  print("-"*100)
  fruit.add("Orange")
  fruit.add("Watermelon")
  fruit.add("Pineapple")
  print(f"After Adding 3 new fruits : {fruit}")
  print("-"*100)
  fruit.remove("Apple")
  fruit.remove("Banana")
  print(f"After Remove 3 new fruits : {fruit}")
fun1()