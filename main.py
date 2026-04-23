class Student:
    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks

students = []

def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")
    
    student = Student(roll, name, marks)
    students.append(student)
    print("Student Added Successfully!")

def view_students():
    if not students:
        print("No students found!")
    else:
        for s in students:
            print(f"Roll: {s.roll}, Name: {s.name}, Marks: {s.marks}")

def search_student():
    roll = input("Enter Roll No to search: ")
    for s in students:
        if s.roll == roll:
            print(f"Found: {s.name}, Marks: {s.marks}")
            return
    print("Student not found!")

def delete_student():
    roll = input("Enter Roll No to delete: ")
    for s in students:
        if s.roll == roll:
            students.remove(s)
            print("Student Deleted!")
            return
    print("Student not found!")

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        break
    else:
        print("Invalid choice!")