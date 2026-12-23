# Q20.Given a list of numbers, use filter() to select numbers greater than 10, then use map() to double them.

numbers = [11, 22, 3, 4, 5, 16, 7, 48, 9, 90]

greater=lambda num:num>10
greater_no=list(filter(greater,numbers))

double=lambda no:no*2
double_no=list(map(double,greater_no))

print(f"list of numbers : {numbers}")
print(f"list of numbers greater than 10 : {greater_no}")
print(f"list of numbers greater than 10 and double of them : {double_no}")