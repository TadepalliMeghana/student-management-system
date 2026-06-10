import sqlite3

conn = sqlite3.connect("student.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    branch TEXT,
    cgpa REAL
)
""")

conn.commit()

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        branch = input("Enter Branch: ")
        cgpa = float(input("Enter CGPA: "))

        cursor.execute(
            "INSERT INTO students(name, branch, cgpa) VALUES (?, ?, ?)",
            (name, branch, cgpa)
        )

        conn.commit()
        print("Student Added Successfully")

    elif choice == "2":
        cursor.execute("SELECT * FROM students")

        records = cursor.fetchall()

        print("\nStudents:")
        for row in records:
            print(row)

    elif choice == "3":
        conn.close()
        print("Thank You")
        break

    else:
        print("Invalid Choice")