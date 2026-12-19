import sqlite3
from app_model.db import get_connection
from auth import hash_password, check_password


def register_user(username, password):
    username = username.strip()

    if not username or not password:
        return False, "Username and password are required"

    if len(password.encode()) > 72:
        return False, "Password must not exceed 72 bytes"

    hashed = hash_password(password)
    conn = get_connection()

    try:
        conn.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            (username, hashed)
        )
        conn.commit()
        return True, "Registration successful"

    except sqlite3.IntegrityError:
        return False, "Username already taken"

    finally:
        conn.close()


def login_user(username, password):
    username = username.strip()

    if not username or not password:
        return False, "Username and password are required"

    if len(password.encode()) > 72:
        return False, "Incorrect username or password"

    conn = get_connection()

    try:
        user = conn.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            (username,)
        ).fetchone()

        if user and check_password(password, user["password_hash"]):
            return True, "Login successful"

        return False, "Incorrect username or password"

    finally:
        conn.close()