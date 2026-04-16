from flask import Flask, request, render_template_string
import os
import sqlite3
import pickle

app = Flask(__name__)

# ----------------------------
# 🔴 SQL Injection
# ----------------------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    username = request.args.get('username')
    password = request.args.get('password')

    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    # ❌ Vulnerable query (SQL Injection)
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)

    result = cursor.fetchone()

    if result:
        return "Login Successful"
    return "Invalid Credentials"


# ----------------------------
# 🔴 Command Injection
# ----------------------------
@app.route('/ping')
def ping():
    ip = request.args.get('ip')

    # ❌ Vulnerable command execution
    output = os.popen(f"ping -c 1 {ip}").read()

    return f"<pre>{output}</pre>"


# ----------------------------
# 🔴 Cross-Site Scripting (XSS)
# ----------------------------
@app.route('/search')
def search():
    query = request.args.get('q')

    # ❌ Reflective XSS
    html = f"<h1>Search Results for: {query}</h1>"
    return render_template_string(html)


# ----------------------------
# 🔴 Local File Inclusion (LFI)
# ----------------------------
@app.route('/readfile')
def read_file():
    filename = request.args.get('file')

    try:
        # ❌ No validation (LFI)
        with open(filename, 'r') as f:
            return f.read()
    except Exception as e:
        return str(e)


# ----------------------------
# 🔴 Insecure Deserialization
# ----------------------------
@app.route('/load')
def load():
    data = request.args.get('data')

    try:
        # ❌ Dangerous: arbitrary code execution possible
        obj = pickle.loads(bytes.fromhex(data))
        return str(obj)
    except Exception as e:
        return str(e)


# ----------------------------
# 🔴 Hardcoded Secret
# ----------------------------
SECRET_KEY = "admin123"  # ❌ Hardcoded secret


# ----------------------------
# 🔴 Debug Mode Enabled
# ----------------------------
if __name__ == '__main__':
    app.run(debug=True)
