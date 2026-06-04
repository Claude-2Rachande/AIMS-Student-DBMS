import sqlite3


def enroll_student():

    connection = sqlite3.connect("aims.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            student_id,
            registration_number,
            first_name,
            last_name
        FROM students
        ORDER BY student_id
    """)

    students = cursor.fetchall()

    print("\n===== AVAILABLE STUDENTS =====")

    if len(students) == 0:
        print("No students found.")
        connection.close()
        return

    for student in students:
        print(student)

    while True:

        student_id = input("\nEnter Student ID: ").strip()

        if not student_id.isdigit():
            print("Student ID must be numeric!")
            continue

        cursor.execute(
            """
            SELECT
                student_id,
                program_id
            FROM students
            WHERE student_id = ?
            """,
            (student_id,)
        )

        student = cursor.fetchone()

        if student is not None:
            break

        print("Student not found!")

    program_id = student[1]

    cursor.execute(
        """
        SELECT
            course_id,
            course_name
        FROM courses
        WHERE program_id = ?
        ORDER BY course_id
        """,
        (program_id,)
    )

    courses = cursor.fetchall()

    print("\n===== AVAILABLE COURSES =====")

    if len(courses) == 0:
        print("No courses available for this program.")
        connection.close()
        return

    for course in courses:
        print(course)

    while True:

        course_id = input("\nEnter Course ID: ").strip()

        if not course_id.isdigit():
            print("Course ID must be numeric!")
            continue

        cursor.execute(
            """
            SELECT *
            FROM courses
            WHERE course_id = ?
            AND program_id = ?
            """,
            (
                course_id,
                program_id
            )
        )

        course = cursor.fetchone()

        if course is not None:
            break

        print("Invalid Course ID for this student's program!")

    try:

        cursor.execute(
            """
            INSERT INTO enrollments
            (
                student_id,
                course_id
            )
            VALUES (?, ?)
            """,
            (
                int(student_id),
                int(course_id)
            )
        )

        connection.commit()
        print("Student enrolled successfully!")

    except sqlite3.IntegrityError:
        print("Student is already enrolled in this course!")

    connection.close()


def view_enrollments():

    connection = sqlite3.connect("aims.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            e.enrollment_id,
            s.registration_number,
            s.first_name,
            s.last_name,
            c.course_name,
            e.enrollment_date
        FROM enrollments e
        JOIN students s
            ON e.student_id = s.student_id
        JOIN courses c
            ON e.course_id = c.course_id
        ORDER BY e.enrollment_id
    """)

    enrollments = cursor.fetchall()

    print("\n===== ENROLLMENTS =====")

    if len(enrollments) == 0:

        print("No enrollments found.")

    else:

        for enrollment in enrollments:

            print(f"\nEnrollment ID: {enrollment[0]}")
            print(f"Registration: {enrollment[1]}")
            print(f"Student: {enrollment[2]} {enrollment[3]}")
            print(f"Course: {enrollment[4]}")
            print(f"Date: {enrollment[5]}")
            print("-" * 40)

    connection.close()


def drop_enrollment():

    connection = sqlite3.connect("aims.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            e.enrollment_id,
            s.first_name,
            s.last_name,
            c.course_name
        FROM enrollments e
        JOIN students s
            ON e.student_id = s.student_id
        JOIN courses c
            ON e.course_id = c.course_id
        ORDER BY e.enrollment_id
    """)

    enrollments = cursor.fetchall()

    print("\n===== CURRENT ENROLLMENTS =====")

    if len(enrollments) == 0:
        print("No enrollments found.")
        connection.close()
        return

    for enrollment in enrollments:
        print(enrollment)

    while True:

        enrollment_id = input("\nEnter Enrollment ID to drop: ").strip()

        if enrollment_id.isdigit():
            break

        print("Enrollment ID must be numeric!")

    cursor.execute(
        """
        SELECT *
        FROM enrollments
        WHERE enrollment_id = ?
        """,
        (enrollment_id,)
    )

    enrollment = cursor.fetchone()

    if enrollment is None:
        print("Enrollment not found!")
        connection.close()
        return

    confirmation = input(
        "Drop this enrollment? (yes/no): "
    ).strip().lower()

    if confirmation in ["yes", "y"]:

        cursor.execute(
            """
            DELETE FROM enrollments
            WHERE enrollment_id = ?
            """,
            (enrollment_id,)
        )

        connection.commit()
        print("Enrollment dropped successfully!")

    else:
        print("Operation cancelled.")

    connection.close()