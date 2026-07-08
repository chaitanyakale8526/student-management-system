import sqlite3


DATABASE = "students.db"


def connect():

    connection = sqlite3.connect(DATABASE)

    connection.row_factory = sqlite3.Row

    return connection


def create_table():

    connection = connect()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (

            student_id INTEGER PRIMARY KEY,

            name TEXT NOT NULL,

            age INTEGER NOT NULL,

            course TEXT NOT NULL,

            marks REAL NOT NULL,

            phone TEXT UNIQUE NOT NULL,

            email TEXT UNIQUE NOT NULL,

            address TEXT NOT NULL,

            country TEXT NOT NULL,
            
            photo TEXT NULL

        )
    """)

    connection.commit()

    connection.close()
    
def add_student(student_id, name, age, course, marks, phone, email, address, country, photo):

    conn = connect()
    cursor = conn.cursor()

    # Check duplicate student_id
    cursor.execute("SELECT * FROM students WHERE student_id = ?", (student_id,))
    if cursor.fetchone():
        conn.close()
        return "Student ID already exists!"

    # Check duplicate phone
    cursor.execute("SELECT * FROM students WHERE phone = ?", (phone,))
    if cursor.fetchone():
        conn.close()
        return "Phone number already exists!"

    # Check duplicate email
    cursor.execute("SELECT * FROM students WHERE email = ?", (email,))
    if cursor.fetchone():
        conn.close()
        return "Email already exists!"

    cursor.execute("""
        INSERT INTO students
        (student_id, name, age, course, marks, phone, email, address, country, photo)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (student_id, name, age, course, marks, phone, email, address, country, photo))

    conn.commit()
    conn.close()

    return "Student added successfully!"

def get_students():

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    conn.close()

    return rows

def search_student(student_id):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students WHERE student_id = ?", (student_id,))
    student = cursor.fetchone()

    conn.close()

    return student

def update_student(student_id, name, age, course, marks, phone, email, address, country, photo):

    conn = connect()
    cursor = conn.cursor()

    # Check if student exists
    cursor.execute("SELECT * FROM students WHERE student_id = ?", (student_id,))
    existing = cursor.fetchone()

    if not existing:
        conn.close()
        return "Student not found!"

    # Check duplicate phone (excluding same student)
    cursor.execute(
        "SELECT * FROM students WHERE phone = ? AND student_id != ?",
        (phone, student_id)
    )
    if cursor.fetchone():
        conn.close()
        return "Phone number already exists!"

    # Check duplicate email (excluding same student)
    cursor.execute(
        "SELECT * FROM students WHERE email = ? AND student_id != ?",
        (email, student_id)
    )
    if cursor.fetchone():
        conn.close()
        return "Email already exists!"

    cursor.execute("""
        UPDATE students
        SET name = ?,
            age = ?,
            course = ?,
            marks = ?,
            phone = ?,
            email = ?,
            address = ?,
            country = ?,
            photo = ?
        WHERE student_id = ?
    """, (name, age, course, marks, phone, email, address, country, photo, student_id))

    conn.commit()
    conn.close()

    return "Student updated successfully!"


def delete_student(student_id):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students WHERE student_id = ?", (student_id,))
    existing = cursor.fetchone()

    if not existing:
        conn.close()
        return "Student not found!"

    cursor.execute("DELETE FROM students WHERE student_id = ?", (student_id,))

    conn.commit()
    conn.close()

    return "Student deleted successfully!"

def get_total_students():

    conn = sqlite3.connect("students.db")

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")

    total = cursor.fetchone()[0]

    conn.close()

    return total


def get_average_marks():

    conn = sqlite3.connect("students.db")

    cursor = conn.cursor()

    cursor.execute("SELECT AVG(marks) FROM students")

    avg = cursor.fetchone()[0]

    conn.close()

    if avg is None:
        return 0

    return round(avg,2)


def get_total_courses():

    conn = sqlite3.connect("students.db")

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(DISTINCT course) FROM students")

    total = cursor.fetchone()[0]

    conn.close()

    return total


def get_total_countries():

    conn = sqlite3.connect("students.db")

    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(DISTINCT country) FROM students")

    total = cursor.fetchone()[0]

    conn.close()

    return total
