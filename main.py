import os

while True:

    print("\n===== AIMS STUDENT DBMS =====")
    print("1. Student Management")
    print("2. Program Management")
    print("3. Course Management")
    print("4. Enrollment Management")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        os.system("python student_menu.py")

    elif choice == "2":

        os.system("python program_menu.py")

    elif choice == "3":

        os.system("python course_menu.py")

    elif choice == "4":

        os.system("python enrollment_menu.py")

    elif choice == "5":

        print("Goodbye!")
        break

    else:

        print("Invalid choice!")