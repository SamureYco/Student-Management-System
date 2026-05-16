# Student Management System

## Description

This project is a Student Management System developed with Python and SQLite3 for the CSE 310 course.
The program demonstrates the use of SQL relational databases by storing and managing information about students, courses, and enrollments.

The software performs CRUD operations:

* Create
* Read
* Update
* Delete

It also demonstrates:

* SQL JOIN queries
* Aggregate functions
* Relational database concepts

---

## Technologies Used

* Python 3
* SQLite3
* SQL
* Visual Studio Code
* GitHub

---

## Features

* Add students
* View students
* Update student information
* Delete students
* Add courses
* Enroll students into courses
* Display enrollments using SQL JOIN
* Use aggregate functions like COUNT() and AVG()

---

## Database Tables

The database contains three relational tables:

1. students
2. courses
3. enrollments

The enrollments table connects students and courses using foreign keys.

---

## How to Run the Project

1. Clone the repository:

```bash id="8fe02u"
git clone https://github.com/yourusername/student-management-system.git
```

2. Open the project folder in VS Code.

3. Run the program:

```bash id="e74l8m"
python main.py
```

---

## Example Output

```text id="9n6q8w"
===== STUDENTS =====
(1, 'Samuel Reyes', 25, 'samuel@email.com')

===== ENROLLMENTS =====
('Samuel Reyes', 'SQL Programming')

===== STATISTICS =====
Total Students: 2
Average Age: 24.5
```

---

## Video Demonstration

YouTube Video Link:
https://youtu.be/your-video-link

---

## GitHub Repository

GitHub Repository Link:
https://github.com/yourusername/student-management-system

---

## Author

Samuel Reyes Condori
