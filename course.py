import sqlite3


def add_course():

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

        program_id = input(
            "\nEnter Program ID: "
        ).strip()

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
            "Invalid Program ID!"
        )

    while True:

        course_name = input(
            "Enter Course Name: "
        ).strip()

        if course_name:
            break

        print(
            "Course Name cannot be empty!"
        )

    cursor.execute(
        """
        INSERT INTO courses
        (
            course_name,
            program_id
        )
        VALUES (?, ?)
        """,
        (
            course_name,
            int(program_id)
        )
    )

    connection.commit()

    print(
        "Course added successfully!"
    )

    connection.close()


def view_courses():

    connection = sqlite3.connect("aims.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            c.course_id,
            c.course_name,
            p.program_name,
            p.specialization
        FROM courses c
        JOIN programs p
        ON c.program_id = p.program_id
        ORDER BY c.course_id
    """)

    courses = cursor.fetchall()

    print("\n===== COURSES =====")

    if len(courses) == 0:

        print("No courses found.")

    else:

        for course in courses:

            print(
                f"\nCourse ID: {course[0]}"
            )
            print(
                f"Course: {course[1]}"
            )
            print(
                f"Program: {course[2]}"
            )
            print(
                f"Specialization: {course[3]}"
            )
            print("-" * 40)

    connection.close()


def update_course():

    while True:

        course_id = input(
            "Enter Course ID to update: "
        ).strip()

        if course_id.isdigit():
            break

        print(
            "Course ID must be numeric!"
        )

    connection = sqlite3.connect("aims.db")
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM courses
        WHERE course_id = ?
        """,
        (course_id,)
    )

    course = cursor.fetchone()

    if course is None:

        print("Course not found!")
        connection.close()
        return

    print("\nCurrent Course:")
    print(course)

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

        new_program_id = input(
            "\nEnter New Program ID: "
        ).strip()

        if not new_program_id.isdigit():

            print(
                "Program ID must be numeric!"
            )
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
            "Invalid Program ID!"
        )

    while True:

        new_course_name = input(
            "Enter New Course Name: "
        ).strip()

        if new_course_name:
            break

        print(
            "Course Name cannot be empty!"
        )

    cursor.execute(
        """
        UPDATE courses
        SET
            course_name = ?,
            program_id = ?
        WHERE course_id = ?
        """,
        (
            new_course_name,
            int(new_program_id),
            int(course_id)
        )
    )

    connection.commit()

    print(
        "Course updated successfully!"
    )

    connection.close()


def delete_course():

    while True:

        course_id = input(
            "Enter Course ID to delete: "
        ).strip()

        if course_id.isdigit():
            break

        print(
            "Course ID must be numeric!"
        )

    connection = sqlite3.connect("aims.db")
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM courses
        WHERE course_id = ?
        """,
        (course_id,)
    )

    course = cursor.fetchone()

    if course is None:

        print("Course not found!")
        connection.close()
        return

    print("\nCourse Found:")
    print(course)

    confirmation = input(
        "Delete this course? (yes/no): "
    ).strip().lower()

    if confirmation in ["yes", "y"]:

        cursor.execute(
            """
            DELETE FROM courses
            WHERE course_id = ?
            """,
            (course_id,)
        )

        connection.commit()

        print(
            "Course deleted successfully!"
        )

    else:

        print(
            "Deletion cancelled."
        )

    connection.close()