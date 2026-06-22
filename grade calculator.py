def calculate_grade(percentage):

    if percentage >= 90:
        return "A+"

    elif percentage >= 80:
        return "A"

    elif percentage >= 70:
        return "B"

    elif percentage >= 60:
        return "C"

    elif percentage >= 50:
        return "D"

    else:
        return "F"


print("===== Student Grade Calculator =====")

student_name = input("Enter Student Name: ")

subjects = int(input("Enter Number of Subjects: "))

total_marks = 0

for i in range(1, subjects + 1):
    marks = float(input(f"Enter marks for Subject {i}: "))
    total_marks += marks

percentage = total_marks / subjects

grade = calculate_grade(percentage)

print("\n===== RESULT =====")
print("Student Name:", student_name)
print("Total Marks:", total_marks)
print("Percentage:", round(percentage, 2), "%")
print("Grade:", grade)
