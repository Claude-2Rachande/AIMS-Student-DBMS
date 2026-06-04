from program import (
add_program,
view_programs,
update_program,
delete_program
)

while True:

    print("\n===== PROGRAM MANAGEMENT =====")
    print("1. Add Program")
    print("2. View Programs")
    print("3. Update Program")
    print("4. Delete Program")
    print("5. Back")

    choice = input("Enter choice: ")

    if choice == "1":
        add_program()

    elif choice == "2":
        view_programs()

    elif choice == "3":
        update_program()

    elif choice == "4":
        delete_program()

    elif choice == "5":
        print("Returning...")
        break

    else:
        print("Invalid choice!")