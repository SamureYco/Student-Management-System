from database import *

# Create database tables
create_tables()

# Add students
add_student("Samuel Reyes", 25, "samuel@email.com")
add_student("Sandra Reyes", 24, "sandra@email.com")

# Add courses
add_course("SQL Programming", 3)
add_course("Python Basics", 4)

# Enroll students in courses
enroll_student(1, 1)
enroll_student(2, 2)

# Show students
print("===== STUDENTS =====")
show_students()

# Show enrollments with JOIN
print("\n===== ENROLLMENTS =====")
show_enrollments()

# Show statistics using aggregate functions
print("\n===== STATISTICS =====")
student_statistics()

# Update a student email
update_student(1, "newemail@email.com")

# Delete one student
delete_student(2)

# Show updated students list
print("\n===== UPDATED STUDENTS =====")
show_students()

