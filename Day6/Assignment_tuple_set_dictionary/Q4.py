# 4. Unique Student Attendance
# • Create two sets representing students attending classes on Monday and Tuesday.
# • Find students who attended both days.
# • Find students who attended only Monday.
# • Find students who attended only Tuesday.

monday = {"Rahul", "Amit", "Sneha", "Priya", "Rohit"}
tuesday = {"Amit", "Sneha", "Kiran", "Pooja", "Rohit"}

both_days = monday.intersection(tuesday)

only_monday = monday.difference(tuesday)

only_tuesday = tuesday.difference(monday)

print("Students attending on Monday:", monday)
print("Students attending on Tuesday:", tuesday)
print("Students attending both days:", both_days)
print("Students attending only Monday:", only_monday)
print("Students attending only Tuesday:", only_tuesday)