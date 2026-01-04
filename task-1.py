# Task 1: Create a Dictionary of Student Marks

# Step 1: Create a dictionary of student names and marks
student_marks = {
    "Sneha": 92,
    "Rahul": 85,
    "Priya": 78,
    "Amit": 88,
    "Neha": 95
}

# Step 2: Ask the user to input a student's name
name = input("Enter the student's name: ")

# Step 3 & 4: Retrieve and display marks or show a message if not found
if name in student_marks:
    print(f"{name}'s marks: {student_marks[name]}")
else:
    print(f"Sorry, no record found for student '{name}'.")