import sqlite3

DB_PASS = "Password@123"  # hardcoded

def init_db():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()

    c.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER, username TEXT, password TEXT)")
    c.execute("INSERT INTO users VALUES (1, 'admin', 'admin123')")
    c.execute("INSERT INTO users VALUES (2, 'test', 'test123')")

    conn.commit()
    conn.close()

def get_users():
    conn = sqlite3.connect("users.db")
    return conn.execute("SELECT * FROM users").fetchall()