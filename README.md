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

### Jean Claude Maniriho

Mastercard Foundation Scholar at AIMS Rwanda pursuing a Master's degree in Mathematical Sciences (Epidemiology), with a strong academic foundation in Mathematical Statistics from the University of Rwanda.

I am a Full-Stack Developer, Data Scientist, and Researcher passionate about applying mathematics, statistics, software engineering, and machine learning to solve real-world problems in public health, education, and decision-making systems.

Currently involved in research on the effects of climate change indicators on the spatial distribution of malaria infections among school children in Kenya, in collaboration with AIMS Rwanda and KEMRI.

### Technical Skills

* Python
* Django
* SQL & Database Design
* SQLite & PostgreSQL
* HTML, CSS, JavaScript
* Git & GitHub
* R Programming
* Statistical Modeling
* Machine Learning
* Survival Analysis
* Spatial Data Analysis

### Areas of Interest

* Epidemiology
* Data Science
* Artificial Intelligence
* Software Development
* Public Health Analytics
* Climate and Health Research
* Database Systems
* Decision Science

### Connect with Me

GitHub: https://github.com/Claude-2Rachande

LinkedIn: https://www.linkedin.com/in/jean-claude-maniriho-3a308929b

### Vision

My goal is to develop innovative data-driven and technology-based solutions that contribute to improving healthcare systems, education, and evidence-based decision-making across Africa.



