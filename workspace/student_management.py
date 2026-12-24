students = []

def add_student():
    roll_number = input("Enter Roll Number: ").strip()
    
    for student in students:
        if student['roll_number'] == roll_number:
            print("Error: A student with this Roll Number already exists!\n")
            return

    name = input("Enter Name: ").strip()
    
    try:
        age = int(input("Enter Age: "))
    except ValueError:
        print("Error: Age must be a valid integer.\n")
        return

    grade = input("Enter Grade: ").strip()

    new_student = {
        'roll_number': roll_number,
        'name': name,
        'age': age,
        'grade': grade
    }

    students.append(new_student)
    print("Student added successfully!\n")

def view_students():
    if not students:
        print("No students found in the system.\n")
        return

    print("\n--- Student Records ---")
    for student in students:
        print(f"Roll Number: {student['roll_number']} | Name: {student['name']} | Age: {student['age']} | Grade: {student['grade']}")
    print("-" * 23 + "\n")

def search_student():
    if not students:
        print("No students found in the system to search.\n")
        return

    roll_number = input("Enter Roll Number to search: ").strip()
    
    for student in students:
        if student['roll_number'] == roll_number:
            print("\n--- Student Found ---")
            print(f"Roll Number: {student['roll_number']}")
            print(f"Name: {student['name']}")
            print(f"Age: {student['age']}")
            print(f"Grade: {student['grade']}")
            print("-" * 21 + "\n")
            return

    print("Student not found.\n")

def main():
    while True:
        print("=== Student Management System ===")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student by Roll Number")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ").strip()
        print()

        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            print("Exiting Student Management System. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 4.\n")

if __name__ == "__main__":
    main()