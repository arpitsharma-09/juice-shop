# app.py
from flask import Flask, request, session, redirect, url_for, render_template_string, send_file
import sqlite3
import os
import hashlib
import pickle
import requests

app = Flask(__name__)
app.secret_key = "supersecretkey"  # ❌ Hardcoded secret

DB = "app.db"

# ----------------------------
# 🔧 Database Init (Insecure)
# ----------------------------
def init_db():
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    cursor.execute("INSERT INTO users (username, password) VALUES ('admin', 'admin123')")
    conn.commit()
    conn.close()

init_db()

# ----------------------------
# 🔴 SQL Injection (Login)
# ----------------------------
@app.route('/login', methods=['GET'])
def login():
    username = request.args.get('username')
    password = request.args.get('password')

    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)

    user = cursor.fetchone()

    if user:
        session['user'] = username
        return "Welcome " + username
    return "Login Failed"


# ----------------------------
# 🔴 Broken Authentication
# ----------------------------
@app.route('/admin')
def admin():
    if session.get('user') == "admin":
        return "Admin Panel - Sensitive Data"
    return "Access Denied"


# ----------------------------
# 🔴 IDOR (Insecure Direct Object Reference)
# ----------------------------
@app.route('/profile')
def profile():
    user_id = request.args.get('id')

    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    cursor.execute(f"SELECT username FROM users WHERE id={user_id}")
    data = cursor.fetchone()

    return f"User Profile: {data}"


# ----------------------------
# 🔴 Command Injection
# ----------------------------
@app.route('/ping')
def ping():
    ip = request.args.get('ip')
    result = os.popen(f"ping -c 1 {ip}").read()
    return "<pre>" + result + "</pre>"


# ----------------------------
# 🔴 File Upload (Unrestricted)
# ----------------------------
@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']
    filepath = os.path.join("uploads", file.filename)

    file.save(filepath)  # ❌ No validation
    return "File uploaded"


# ----------------------------
# 🔴 LFI / Path Traversal
# ----------------------------
@app.route('/download')
def download():
    filename = request.args.get('file')
    return send_file(filename)  # ❌ No validation


# ----------------------------
# 🔴 XSS (Stored + Reflected)
# ----------------------------
comments = []

@app.route('/comment', methods=['GET', 'POST'])
def comment():
    if request.method == 'POST':
        text = request.form.get('text')
        comments.append(text)  # ❌ Stored XSS

    output = "<h1>Comments</h1>"
    for c in comments:
        output += f"<p>{c}</p>"

    return render_template_string(output)


@app.route('/search')
def search():
    q = request.args.get('q')
    return f"<h2>Results for {q}</h2>"  # ❌ Reflected XSS


# ----------------------------
# 🔴 Insecure Deserialization
# ----------------------------
@app.route('/deserialize')
def deserialize():
    data = request.args.get('data')

    try:
        obj = pickle.loads(bytes.fromhex(data))  # ❌ RCE possible
        return str(obj)
    except Exception as e:
        return str(e)


# ----------------------------
# 🔴 SSRF
# ----------------------------
@app.route('/fetch')
def fetch():
    url = request.args.get('url')
    response = requests.get(url)  # ❌ No validation
    return response.text


# ----------------------------
# 🔴 Weak Password Hashing
# ----------------------------
@app.route('/register', methods=['POST'])
def register():
    username = request.form.get('username')
    password = request.form.get('password')

    hashed = hashlib.md5(password.encode()).hexdigest()  # ❌ Weak hashing

    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    cursor.execute(f"INSERT INTO users (username, password) VALUES ('{username}', '{hashed}')")
    conn.commit()

    return "User Registered"


# ----------------------------
# 🔴 Open Redirect
# ----------------------------
@app.route('/redirect')
def open_redirect():
    next_url = request.args.get('next')
    return redirect(next_url)  # ❌ No validation


# ----------------------------
# 🔴 Sensitive Data Exposure
# ----------------------------
@app.route('/config')
def config():
    return {
        "db": DB,
        "secret_key": app.secret_key
    }


# ----------------------------
# 🔴 Debug Mode Enabled
# ----------------------------
if __name__ == "__main__":
    app.run(debug=True)
