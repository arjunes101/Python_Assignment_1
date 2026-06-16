# Dictionary to store student grades
students = {}

while True:
    print("\n1. Add Student")
    print("2. Update Grade")
    print("3. Print All Grades")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter student name: ")
        grade = input("Enter grade: ")

        if name in students:
            print("Student already exists!")
        else:
            students[name] = grade
            print("Student added successfully.")

    elif choice == 2:
        name = input("Enter student name to update: ")

        if name in students:
            grade = input("Enter new grade: ")
            students[name] = grade
            print("Grade updated successfully.")
        else:
            print("Student not found!")

    elif choice == 3:
        if len(students) == 0:
            print("No student records available.")
        else:
            print("\nStudent Grades:")
            for name, grade in students.items():
                print(name, ":", grade)

    elif choice == 4:
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please try again.")