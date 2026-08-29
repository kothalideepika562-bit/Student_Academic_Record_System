import sqlite3
DB_NAME = "academic_records.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    conn.execute("""CREATE TABLE IF NOT EXISTS academic_records(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        roll_no TEXT NOT NULL, name TEXT NOT NULL, course TEXT NOT NULL,
        year TEXT NOT NULL, semester TEXT NOT NULL, subject TEXT NOT NULL,
        marks REAL NOT NULL, attendance REAL NOT NULL, grade TEXT NOT NULL)""")
    conn.commit()
    conn.close()
