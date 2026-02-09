def add_student(students):
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty")
        return
    try:
       age = int(input("Enter student age:"))
    except ValueError:
        print("Please enter a valid number for age")
        return

    if age <= 0:
        print("Invalid age")
        return

    category = "Adult" if age >= 18 else "Minor"
    students.append({"name": name, "age": age, "category": category})
    print("Student added successfully")

def show_students(students):
    if not students:
        print("No student found")
        return

    students_sorted = sorted(students, key=lambda x:x['age'])
    for s in students_sorted:
        print(f"{s['name']} | {s['age']} | {s['category']}")

def show_reports(students):
    total_age = 0
    adults = 0
    minors = 0
    max_age = students[0]["age"]
    min_age = students[0]["age"]

    for s in students:
        age = s["age"]
        total_age += age

        if age >= 18:
            adults += 1
        else:
            minors += 1

        if age > max_age:
            max_age = age
        if age < min_age:
            min_age = age

    avg  =round(total_age / len(students), 2)

    print("\n================== STUDENT REPORT ==================")
    print(f"Total Students: {len(students)}")
    print(f"Adults: {adults}")
    print(f"Minors: {minors}")
    print(f"Max age: {max_age}")
    print(f"Min age: {min_age}")
    print(f"Average age: {avg}")
    print("====================================================\n")

    # ---------- MAIN ----------


students = []

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Show Report")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_student(students)
    elif choice == "2":
        show_students(students)
    elif choice == "3":
        if students:
            show_reports(students)
        else:
            print("No students to analyze")
    elif choice == "4":
        print("Exiting program...")
        break
    else:
        print("Invalid choice")


