import sqlite3


def add_student():

    while True:

        registration_number = input(
            "Enter Registration Number (e.g. AIMS20258056): "
        ).strip().upper()

        if (
            registration_number.startswith("AIMS")
            and len(registration_number) > 4
            and registration_number[4:].isdigit()
        ):
            break

        print(
            "Invalid format! Use AIMS followed by digits only."
        )

    connection = sqlite3.connect("aims.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            program_id,
            program_name,
            specialization
        FROM programs
    """)

    programs = cursor.fetchall()

    print("\n===== AVAILABLE PROGRAMS =====")

    if len(programs) == 0:
        print("No programs available.")
        connection.close()
        return

    for program in programs:
        print(program)

    while True:

        program_id = input("\nEnter Program ID: ").strip()

        if not program_id.isdigit():
            print("Program ID must be numeric!")
            continue

        cursor.execute(
            """
            SELECT *
            FROM programs
            WHERE program_id = ?
            """,
            (program_id,)
        )

        program = cursor.fetchone()

        if program is not None:
            break

        print(
            "Invalid Program ID! Please choose an existing program."
        )

    while True:

        first_name = input("Enter First Name: ").strip()

        if first_name:
            break

        print("First Name cannot be empty!")

    while True:

        last_name = input("Enter Last Name: ").strip()

        if last_name:
            break

        print("Last Name cannot be empty!")

    try:

        cursor.execute(
            """
            INSERT INTO students
            (
                registration_number,
                first_name,
                last_name,
                program_id
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                registration_number,
                first_name,
                last_name,
                int(program_id)
            )
        )

        connection.commit()
        print("Student added successfully!")

    except sqlite3.IntegrityError:
        print("Error: Registration Number already exists!")

    connection.close()


def view_students():

    connection = sqlite3.connect("aims.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            s.student_id,
            s.registration_number,
            s.first_name,
            s.last_name,
            p.program_name,
            p.specialization
        FROM students s
        LEFT JOIN programs p
        ON s.program_id = p.program_id
        ORDER BY s.student_id
    """)

    students = cursor.fetchall()

    print("\n===== STUDENTS =====")

    if len(students) == 0:

        print("No students found.")

    else:

        for student in students:

            print(f"\nID: {student[0]}")
            print(f"Registration: {student[1]}")
            print(f"Name: {student[2]} {student[3]}")
            print(f"Program: {student[4]}")
            print(f"Specialization: {student[5]}")
            print("-" * 40)

    connection.close()


def update_student():

    while True:

        student_id = input("Enter Student ID to update: ").strip()

        if student_id.isdigit():
            break

        print("Student ID must be numeric!")

    connection = sqlite3.connect("aims.db")
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM students
        WHERE student_id = ?
        """,
        (student_id,)
    )

    student = cursor.fetchone()

    if student is None:
        print("Student not found!")
        connection.close()
        return

    print("\nCurrent Record:")
    print(student)

    while True:

        new_registration_number = input(
            "Enter New Registration Number: "
        ).strip().upper()

        if (
            new_registration_number.startswith("AIMS")
            and len(new_registration_number) > 4
            and new_registration_number[4:].isdigit()
        ):
            break

        print(
            "Invalid format! Use AIMS followed by digits only."
        )

    cursor.execute("""
        SELECT
            program_id,
            program_name,
            specialization
        FROM programs
    """)

    programs = cursor.fetchall()

    print("\n===== AVAILABLE PROGRAMS =====")

    for program in programs:
        print(program)

    while True:

        new_program_id = input("\nEnter New Program ID: ").strip()

        if not new_program_id.isdigit():
            print("Program ID must be numeric!")
            continue

        cursor.execute(
            """
            SELECT *
            FROM programs
            WHERE program_id = ?
            """,
            (new_program_id,)
        )

        program = cursor.fetchone()

        if program is not None:
            break

        print(
            "Invalid Program ID! Please choose an existing program."
        )

    while True:

        new_first_name = input("Enter New First Name: ").strip()

        if new_first_name:
            break

        print("First Name cannot be empty!")

    while True:

        new_last_name = input("Enter New Last Name: ").strip()

        if new_last_name:
            break

        print("Last Name cannot be empty!")

    try:

        cursor.execute(
            """
            UPDATE students
            SET
                registration_number = ?,
                first_name = ?,
                last_name = ?,
                program_id = ?
            WHERE student_id = ?
            """,
            (
                new_registration_number,
                new_first_name,
                new_last_name,
                int(new_program_id),
                int(student_id)
            )
        )

        connection.commit()
        print("Student updated successfully!")

    except sqlite3.IntegrityError:
        print("Error: Registration Number already exists!")

    connection.close()


def delete_student():

    while True:

        student_id = input("Enter Student ID to delete: ").strip()

        if student_id.isdigit():
            break

        print("Student ID must be numeric!")

    connection = sqlite3.connect("aims.db")
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM students
        WHERE student_id = ?
        """,
        (student_id,)
    )

    student = cursor.fetchone()

    if student is None:
        print("Student not found!")
        connection.close()
        return

    print("\nStudent Found:")
    print(student)

    confirmation = input(
        "\nAre you sure you want to delete this student? (yes/no): "
    ).strip().lower()

    if confirmation in ["yes", "y"]:

        cursor.execute(
            """
            DELETE FROM students
            WHERE student_id = ?
            """,
            (student_id,)
        )

        connection.commit()
        print("Student deleted successfully!")

    else:
        print("Deletion cancelled.")

    connection.close()