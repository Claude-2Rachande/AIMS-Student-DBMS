import sqlite3

connection = sqlite3.connect("aims.db")

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
student_id INTEGER PRIMARY KEY AUTOINCREMENT,
registration_number TEXT UNIQUE NOT NULL,
first_name TEXT NOT NULL,
last_name TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS courses(
course_id INTEGER PRIMARY KEY AUTOINCREMENT,
course_name TEXT NOT NULL UNIQUE
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS programs(
program_id INTEGER PRIMARY KEY AUTOINCREMENT,
program_name TEXT NOT NULL UNIQUE
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS enrollments(
enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
student_id INTEGER NOT NULL,
course_id INTEGER NOT NULL,
FOREIGN KEY(student_id) REFERENCES students(student_id),
FOREIGN KEY(course_id) REFERENCES courses(course_id)
)
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS programs(
program_id INTEGER PRIMARY KEY AUTOINCREMENT,
program_name TEXT NOT NULL UNIQUE,
specialization TEXT,
duration_months INTEGER
)
""")
connection.commit()
connection.close()

print("Database created successfully!")
