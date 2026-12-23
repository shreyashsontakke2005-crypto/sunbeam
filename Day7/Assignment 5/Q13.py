# Q13.Use filter() to extract numbers greater than 50 from a list.

numbers=[12,3,4,44,56,79,30,50,60,80,89]

greater=lambda num:num>50
greater_50=list(filter(greater,numbers))

print(f"list of numbers : {numbers}")
print(f"Numbers greater than 50 from a list. : {greater_50}")
