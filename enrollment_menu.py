from enrollment import (
    enroll_student,
    view_enrollments,
    drop_enrollment
)

while True:

    print("\n===== ENROLLMENT MANAGEMENT =====")
    print("1. Enroll Student")
    print("2. View Enrollments")
    print("3. Drop Enrollment")
    print("4. Back")

    choice = input(
        "Enter choice: "
    )

    if choice == "1":

        enroll_student()

    elif choice == "2":

        view_enrollments()

    elif choice == "3":

        drop_enrollment()

    elif choice == "4":

        print("Returning...")
        break

    else:

        print("Invalid choice!")