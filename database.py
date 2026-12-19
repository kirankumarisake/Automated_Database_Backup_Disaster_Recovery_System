
import sqlite3

from config import DB_PATH
from logger import log_info, log_error, log_success


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_database():

    connection = None

    try:

        connection = get_connection()
        cursor = connection.cursor()

        # Create students table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                course TEXT NOT NULL,
                email TEXT UNIQUE
            )
        """)

        # Sample student records
        students = [
            ("Kiran", "CSE", "kiran@example.com"),
            ("Ravi", "ECE", "ravi@example.com"),
            ("Priya", "IT", "priya@example.com")
        ]

        cursor.executemany("""
            INSERT OR IGNORE INTO students (name, course, email)
            VALUES (?, ?, ?)
        """, students)

        connection.commit()

        print("Database created successfully!")
        print("Student records initialized.")

        log_success("Database created and student records initialized.")

    except sqlite3.Error as error:

        print("Database error:", error)
        log_error(f"Database creation failed: {error}")

    finally:

        if connection is not None:
            connection.close()


def display_students():

    connection = None

    try:

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM students")
        records = cursor.fetchall()

        print("\n----- STUDENT RECORDS -----")

        if not records:
            print("No student records found.")

        else:
            for record in records:
                print(record)

        log_info("Student records displayed.")

    except sqlite3.Error as error:

        print("Database error:", error)
        log_error(f"Database display failed: {error}")

    finally:

        if connection is not None:
            connection.close()


if __name__ == "__main__":

    create_database()
    display_students()
