import sqlite3
from utils.security import hash_password, verify_password

DB_NAME = "database/weather_app.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def register_user(full_name, username, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id FROM users WHERE username = ?", (username.strip(),))
    if cursor.fetchone():
        conn.close()
        return False, "Username already exists."

    hashed = hash_password(password)
    cursor.execute(
        "INSERT INTO users (full_name, username, password_hash) VALUES (?, ?, ?)",
        (full_name.strip(), username.strip(), hashed),
    )
    conn.commit()
    conn.close()
    return True, "Account created successfully. Please login."


def login_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT full_name, username, password_hash FROM users WHERE username = ?",
        (username.strip(),),
    )
    row = cursor.fetchone()
    conn.close()

    if row and verify_password(password, row[2]):
        return True, {"full_name": row[0], "username": row[1]}
    return False, None
