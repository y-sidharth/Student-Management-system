# sms_app.py
# Main menue for Student Management System
from sms_core import add_student, view_students, search_student, update_student, delete_student, read_int

def main_menu():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add New Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        choice = read_int("Select ur Option: ")
        if choice == 1:
            add_student()
        elif choice == 2:
            view_students()
        elif choice == 3:
            search_student()
        elif choice == 4:
            update_student()
        elif choice == 5:
            delete_student()
        elif choice == 6:
            print("Thank you Sir Bye..BYe..!")
            break
        else:
            print("Please select correction Option sir..")
if __name__ == "__main__":
    main_menu()