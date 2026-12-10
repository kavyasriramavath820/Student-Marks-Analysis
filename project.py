print("STUDENT MARKS ANALYSIS SYSTEM")
num_students = int(input("Enter number of students: "))

for i in range(1, num_students + 1):
    print(f"\nEnter details for Student {i}")
    name = input("Enter student name: ")
    
    python_marks = int(input("Enter marks in Python: "))
    java_marks = int(input("Enter marks in Java: "))
    c_marks = int(input("Enter marks in C: "))
    math_marks = int(input("Enter marks in Mathematics: "))
    english_marks = int(input("Enter marks in English: "))

    # Calculate Total, Average, and Grade
    total = python_marks + java_marks + c_marks + math_marks + english_marks
    average = total / 5

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    # Print Performance Report
    print("\n========== STUDENT PERFORMANCE REPORT ==========")
    print(f"Student Name: {name}")
    print("-" * 48)
    print(f"Python : {python_marks}")
    print(f"Java : {java_marks}")
    print(f"C : {c_marks}")
    print(f"Mathematics : {math_marks}")
    print(f"English : {english_marks}")
    print("-" * 48)
    print(f"Total Marks : {total} / 500")
    print(f"Average : {average:.2f}%")
    print(f"Grade : {grade}")
    print("=" * 48)