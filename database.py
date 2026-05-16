import sqlite3

# Connect to the database
def connect_db():
    conn = sqlite3.connect("student.db")
    return conn


# Create database tables
def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    with open("schema.sql", "r") as file:
        sql_script = file.read()

    cursor.executescript(sql_script)

    conn.commit()
    conn.close()


# Add a new student
def add_student(name, age, email):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO students(name, age, email, created_at)
    VALUES (?, ?, ?, DATE('now'))
    """, (name, age, email))

    conn.commit()
    conn.close()


# Display all students
def show_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    for student in students:
        print(student)

    conn.close()


# Update student email
def update_student(student_id, new_email):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE students
    SET email = ?
    WHERE id = ?
    """, (new_email, student_id))

    conn.commit()
    conn.close()


# Delete a student
def delete_student(student_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM students
    WHERE id = ?
    """, (student_id,))

    conn.commit()
    conn.close()


# Add a new course
def add_course(course_name, credits):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO courses(course_name, credits)
    VALUES (?, ?)
    """, (course_name, credits))

    conn.commit()
    conn.close()


# Enroll a student in a course
def enroll_student(student_id, course_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO enrollments(student_id, course_id, enrollment_date)
    VALUES (?, ?, DATE('now'))
    """, (student_id, course_id))

    conn.commit()
    conn.close()


# Show enrollments using JOIN
def show_enrollments():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT students.name, courses.course_name
    FROM enrollments
    JOIN students ON enrollments.student_id = students.id
    JOIN courses ON enrollments.course_id = courses.id
    """)

    data = cursor.fetchall()

    for row in data:
        print(row)

    conn.close()


# Show aggregate statistics
def student_statistics():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()

    cursor.execute("SELECT AVG(age) FROM students")
    average_age = cursor.fetchone()

    print("Total Students:", total_students[0])
    print("Average Age:", average_age[0])

    conn.close()

