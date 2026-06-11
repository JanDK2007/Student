# Student Grading System

print("===== STUDENT GRADING SYSTEM =====")

# Input student details
name = input("Enter Student Name: ")
roll_no = input("Enter Roll Number: ")

# Input marks
subject1 = float(input("Enter marks for Subject 1: "))
subject2 = float(input("Enter marks for Subject 2: "))
subject3 = float(input("Enter marks for Subject 3: "))
subject4 = float(input("Enter marks for Subject 4: "))
subject5 = float(input("Enter marks for Subject 5: "))

# Calculate total and percentage
total = subject1 + subject2 + subject3 + subject4 + subject5
percentage = total / 5

# Determine grade
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
else:
    grade = "F"

# Determine pass/fail
if (subject1 >= 35 and subject2 >= 35 and subject3 >= 35 and
    subject4 >= 35 and subject5 >= 35):
    result = "PASS"
else:
    result = "FAIL"

# Display result
print("\n===== RESULT =====")
print("Student Name :", name)
print("Roll Number  :", roll_no)
print("Total Marks  :", total, "/ 500")
print("Percentage   :", round(percentage, 2), "%")
print("Grade        :", grade)
print("Result       :", result)