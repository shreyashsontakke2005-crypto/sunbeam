# 3. Student Marks Management System
# • Store student names and their marks in a dictionary.
# • Add new students.
# • Search for a student.
# • Update marks.
# • Delete a student.
# • Display the topper

students = {
    "Rahul": 85,
    "Amit": 90,
    "Sneha": 95,
    "Priya": 80
}

print("Student Records:", students)

students["Rohit"] = 88
print("\nAfter adding new student:", students)

name = input("\nEnter student name to search: ")

if name in students:
    print(name, "marks:", students[name])
else:
    print("Student not found")

name = input("\nEnter student name to update marks: ")

if name in students:
    marks = int(input("Enter new marks: "))
    students[name] = marks
    print("Marks updated successfully")
else:
    print("Student not found")

name = input("\nEnter student name to delete: ")

if name in students:
    del students[name]
    print("Student deleted successfully")
else:
    print("Student not found")

print("\nFinal Student Records:", students)

if students:
    topper = max(students, key=students.get)
    print("\nTopper:", topper)
    print("Highest Marks:", students[topper])
else:
    print("\nNo student records available")