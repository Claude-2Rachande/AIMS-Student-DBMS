
import sqlite3


def add_program():

    program_name = input("Enter Program Name: ")
    specialization = input("Enter Specialization: ")
    duration_months = input("Enter Duration (Months): ")

    connection = sqlite3.connect("aims.db")
    cursor = connection.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO programs
            (program_name, specialization, duration_months)
            VALUES (?, ?, ?)
            """,
            (
                program_name,
                specialization,
                duration_months
            )
        )

        connection.commit()

        print("Program added successfully!")

    except sqlite3.IntegrityError:

        print("Program already exists!")

    connection.close()


def view_programs():

    connection = sqlite3.connect("aims.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM programs
    """)

    programs = cursor.fetchall()

    print("\n===== PROGRAMS =====")

    if len(programs) == 0:

        print("No programs found.")

    else:

        for program in programs:
            print(program)

    connection.close()


def update_program():

    program_id = input(
        "Enter Program ID to update: "
    )

    connection = sqlite3.connect("aims.db")
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM programs
        WHERE program_id = ?
        """,
        (program_id,)
    )

    program = cursor.fetchone()

    if program is None:

        print("Program not found!")

        connection.close()
        return

    print("\nCurrent Record:")
    print(program)

    program_name = input(
        "Enter New Program Name: "
    )

    specialization = input(
        "Enter New Specialization: "
    )

    duration_months = input(
        "Enter New Duration (Months): "
    )

    cursor.execute(
        """
        UPDATE programs
        SET
            program_name = ?,
            specialization = ?,
            duration_months = ?
        WHERE program_id = ?
        """,
        (
            program_name,
            specialization,
            duration_months,
            program_id
        )
    )

    connection.commit()

    print("Program updated successfully!")

    connection.close()


def delete_program():

    program_id = input(
        "Enter Program ID to delete: "
    )

    connection = sqlite3.connect("aims.db")
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM programs
        WHERE program_id = ?
        """,
        (program_id,)
    )

    program = cursor.fetchone()

    if program is None:

        print("Program not found!")

        connection.close()
        return

    print(program)

    confirmation = input(
        "Delete this program? (yes/no): "
    ).lower()

    if confirmation == "yes":

        cursor.execute(
            """
            DELETE FROM programs
            WHERE program_id = ?
            """,
            (program_id,)
        )

        connection.commit()

        print("Program deleted successfully!")

    else:

        print("Deletion cancelled.")

    connection.close()
