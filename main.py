students = []

print("Welcome to the Student Data Organizer!")

def add_student():
    print("\nEnter student details:")

    student_id = input("Student ID: ")
    name = input("Name: ")
    age = int(input("Age: "))
    grade = input("Grade: ")
    dob = input("Date of Birth (YYYY-MM-DD): ")

    subjects = input("Subjects (comma-separated): ")
    subjects = subjects.split(",")

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "grade": grade,
        "dob": dob,
        "subjects": subjects
    }

    students.append(student)

    print("\nStudent added successfully!")

def display_students():

    if len(students) == 0:
        print("No students found!")
    else:
        for student in students:
            print("\nStudent ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Grade:", student["grade"])
            print("Date of Birth:", student["dob"])
            print("Subjects:", ", ".join(student["subjects"]))

def update_student():
    student_id = input("\nEnter Student ID to update: ")

    for student in students:
        if student["id"] == student_id:

            print("\nEnter new student details:")

            student["name"] = input("New Name: ")
            student["age"] = int(input("New Age: "))
            student["grade"] = input("New Grade: ")
            student["dob"] = input("New Date of Birth: ")

            subjects = input("New Subjects (comma-separated): ")
            student["subjects"] = subjects.split(",")

            print("\nStudent information updated successfully!")
            return

    print("Student not found!")

def delete_student():
    student_id = input("\nEnter Student ID to delete: ")

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            print("\nStudent deleted successfully!")
            return

    print("Student not found!")

def display_subjects():

    all_subjects = []

    for student in students:
        for subject in student["subjects"]:
            subject = subject.strip()

            if subject not in all_subjects:
                all_subjects.append(subject)

    if len(all_subjects) == 0:
        print("No subjects available!")
    else:
        for subject in all_subjects:
            print("-", subject)

while True:

    print("\nSelect an option:")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Update Student Information")
    print("4. Delete Student")
    print("5. Display Subjects Offered")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        display_subjects()

    elif choice == "6":
        print("\nThank you for using Student Data Organizer!")
        break

    else:
        print("\nInvalid choice! Please select 1 to 6.")
