from course import (
    add_course,
    view_courses,
    update_course,
    delete_course
)

while True:

    print("\n===== COURSE MANAGEMENT =====")
    print("1. Add Course")
    print("2. View Courses")
    print("3. Update Course")
    print("4. Delete Course")
    print("5. Back")

    choice = input("Enter choice: ")

    if choice == "1":
        add_course()

    elif choice == "2":
        view_courses()

    elif choice == "3":
        update_course()

    elif choice == "4":
        delete_course()

    elif choice == "5":
        print("Returning...")
        break

    else:
        print("Invalid choice!")