students = []

def add_student():
    name = input("Enter name: ")
    age = input("Enter age: ")
    students.append({"name": name, "age": age})
    print("Student added successfully!")

def view_students():
    if not students:
        print("No students found")
    else:
        for i, student in enumerate(students):
            print(f"{i+1}. Name: {student['name']}, Age: {student['age']}")

def delete_student():
    view_students()
    index = int(input("Enter student number to delete: ")) - 1
    if 0 <= index < len(students):
        students.pop(index)
        print("Student deleted")
    else:
        print("Invalid choice")

def main():
    while True:
        print("\n1. Add Student")
        print("2. View Students")
        print("3. Delete Student")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            delete_student()
        elif choice == "4":
            break
        else:
            print("Invalid option")

main()