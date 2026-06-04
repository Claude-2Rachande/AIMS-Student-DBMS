# AIMS Student Database Management System (DBMS)

## Overview

The AIMS Student Database Management System (DBMS) is a Python and SQLite-based application developed to manage academic information within an institution. The system allows administrators to manage programs, students, courses, and enrollments through a structured relational database.

This project demonstrates the implementation of CRUD (Create, Read, Update, Delete) operations using Python and SQLite.

---

## Features

### Program Management

* Add Program
* View Programs
* Update Programs
* Delete Programs

### Student Management

* Add Student
* View Students
* Update Students
* Delete Students
* Assign students to academic programs

### Course Management

* Add Course
* View Courses
* Update Courses
* Delete Courses
* Associate courses with specific programs

### Enrollment Management

* Enroll students in courses
* View enrollments
* Drop enrollments
* Restrict enrollment to courses belonging to the student's program
* Prevent duplicate enrollments

---

## Database Structure

### Programs

* program_id
* program_name
* specialization
* duration_months

### Students

* student_id
* registration_number
* first_name
* last_name
* program_id

### Courses

* course_id
* course_name
* program_id

### Enrollments

* enrollment_id
* student_id
* course_id
* enrollment_date

---

## Technologies Used

* Python 3
* SQLite3
* SQL
* Git
* GitHub

---

## Project Structure

AIMS-Student-DBMS/

├── main.py

├── student.py

├── student_menu.py

├── program.py

├── program_menu.py

├── course.py

├── course_menu.py

├── enrollment.py

├── enrollment_menu.py

├── create_database.py

├── schema.sql

├── README.md

---

## How to Run

1. Clone the repository:

git clone <repository-link>

2. Navigate to the project folder:

cd AIMS-Student-DBMS

3. Create the database:

python create_database.py

4. Run the application:

python main.py

---

## Future Improvements

* User authentication and login
* Grades management
* GPA calculation
* Student transcripts
* Semester management
* Lecturer management
* Web-based interface using Django
* PostgreSQL integration
* Cloud deployment

---

## Author

Jean Claude Maniriho

Mastercard Foundation Scholar – AIMS Rwanda

Mathematical Statistics and Data Science

GitHub: https://github.com/Claude-2Rachande

---

## License

This project is developed for educational and academic purposes.
