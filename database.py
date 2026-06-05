import sqlite3

DB_NAME = "student_management.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        roll_number TEXT UNIQUE NOT NULL,
        marks INTEGER NOT NULL,
        result TEXT NOT NULL,
        grade TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()