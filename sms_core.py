# sms_core.py
# Core functions for Student Management Syste
MAX_STUDENTS = 8
students = []

def read_int(prompt="Enter a number: "):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a correct number")

def add_student():
    if len(students) >= MAX_STUDENTS:
        print("Cannot add more students..Limited admission only...")
        return
    id_ = read_int("Enter ID: ")
    name = input("Enter Name: ").strip()
    course = input("Enter Course CSE ECE IT AIML TIMPS: ").strip().upper()
    if course not in ["CSE", "ECE", "IT", "AIML", "TIMPS"]:
        print("Invalid course Choose from CSE ECE IT AIML TIMPS")
        return
    marks = read_int("Enter Marks: ")
    student = {"id": id_, "name": name, "course": course, "marks": marks}
    students.append(student)
    print("Eyyuu..Student added successfully")
def view_students():
    if not students:
        print("No students found 'type correctly'")
        return
    print("\nID\tName\t\tCourse\tMarks")
    for st in students:
        print(f"{st['id']}\t{st['name']:<12}\t{st['course ']}\t{st['marks']}")

def search_student():
    key = input("Enter Student ID or Name to search: ").strip()
    found = False
    for st in students:
        if str(st['id']) == key or st['name'].lower() == key.lower():
            print("Found:", st)
            found = True
    if not found:
        print("Student not found Sir")

def update_student():
    id_ = read_int("Enter Student ID to update: ")
    for st in students:
        if st['id'] == id_:
            choice = input("What to update C for Coursu M for Markulu 'in captal lerrers': ").strip().upper()
            if choice == "C":
                new_course = input("Enter new Course CSE ECE IT AIML TIMPS 'in capta letters': ").strip().upper()
                if new_course not in ["CSE", "ECE", "IT", "AIML", "TIMPS"]:
                    print("Invalid course Update cancelled")
                    return
                st['course'] = new_course
            elif choice == "M":
                new_marks = read_int("Enter new Marks Sir: ")
                st['marks'] = new_marks
            else:
                print("wrong option Sir Update cancelled")
                return
            print("Student updated successfully")
            return
    print("Student not found")

def delete_student():
    id_ = read_int("Enter Student ID to delete: ")
    for st in students:
        if st['id'] == id_:
            students.remove(st)
            print("Student removed")
            return
    print("Student not found Sir 'plese cheek again'")