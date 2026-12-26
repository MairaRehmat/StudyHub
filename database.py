
import sqlite3

def connect_db():
    return sqlite3.connect("studyhub.db")


def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    # GROUPS TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS groups (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        subject TEXT NOT NULL
    )
    """)

    # GROUP MEMBERS TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS group_members (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        group_id INTEGER,
        student_name TEXT,
        UNIQUE(group_id, student_name)
    )
    """)

    # MESSAGES TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        group_id INTEGER,
        student_name TEXT,
        message TEXT
    )
    """)

    # GROUP NOTES TABLE
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS notes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        group_id INTEGER,
        student_name TEXT,
        filename TEXT,
        file_path TEXT,
        uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()
