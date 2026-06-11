import random

mark = random.randint(0, 100)

if mark >= 90:
    grade = "A" 
elif mark >= 80:
    grade = "B"
elif mark >= 70:
    grade = "C"
elif mark >= 60:
    grade = "D"
else:
    grade = "F"

print("Mark:", mark)
print("Grade:", grade)