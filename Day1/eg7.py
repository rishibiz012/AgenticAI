#Conditional statements in Python with else if

a = int(input("Enter Marks: "))
grade = ""
if a >= 90:
    grade = "A"
elif a >= 80:
    grade = "B"
elif a >= 70:
    grade = "C"
elif a >= 60:
    grade = "D"
else:
    grade = "F" 

print("Grade:", grade)