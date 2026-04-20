from flask import Flask, request
import sqlite3
import os

app = Flask(__name__)

# ----------------------------
# 🔴 1. SQL Injection
# ----------------------------
@app.route('/login', methods=['GET'])
def login():
    username = request.args.get('username')
    password = request.args.get('password')

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    # ❌ Vulnerable query (string concatenation)
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)

    result = cursor.fetchone()
    if result:
        return "Login successful"
    else:
        return "Invalid credentials"


# ----------------------------
# 🔴 2. Cross-Site Scripting (XSS)
# ----------------------------
@app.route('/search')
def search():
    q = request.args.get('q')

    # ❌ Directly returning user input (reflected XSS)
    return f"<h1>Results for: {q}</h1>"


# ----------------------------
# 🔴 3. Command Injection
# ----------------------------
@app.route('/ping')
def ping():
    ip = request.args.get('ip')

    # ❌ Unsafe system command
    os.system("ping -c 1 " + ip)

    return "Ping executed"


# ----------------------------
# Run app
# ----------------------------
if __name__ == '__main__':
    app.run(debug=True)
