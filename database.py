import sqlite3
import os

def connect_db():
    os.makedirs("data", exist_ok=True)
    return sqlite3.connect("data/choir.db", check_same_thread=False)

def create_tables():
    conn = connect_db()
    c = conn.cursor()

    # ---------------- CHOIR TABLE ----------------
    c.execute("""
    CREATE TABLE IF NOT EXISTS choir_data (
        id INTEGER PRIMARY KEY,
        choir TEXT,
        name TEXT,
        identification_no TEXT UNIQUE,
        gender TEXT
    )
    """)

    # ---------------- GRADUATION TABLE ----------------
    c.execute("""
    CREATE TABLE IF NOT EXISTS graduation_data (
        id INTEGER PRIMARY KEY,
        name TEXT,
        institute TEXT,
        course_name TEXT,
        duration TEXT,
        year_of_graduation INTEGER,
        identification_no TEXT
    )
    """)

    # ---------------- USERS TABLE ----------------
    c.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        username TEXT UNIQUE,
        password TEXT,
        role TEXT
    )
    """)

    # ---------------- DEFAULT ADMIN ----------------
    c.execute("""
    INSERT OR IGNORE INTO users (username, password, role)
    VALUES ('admin', '03ac674216f3e15c761ee1a5e255f067953623c8b388b4459e13f978d7c846f4', 'admin')
    """)

    conn.commit()
    conn.close()