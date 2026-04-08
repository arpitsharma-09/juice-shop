from flask import Flask, request, jsonify
import sqlite3
import os

app = Flask(__name__)

DB_PATH = "users.db"
JWT_SECRET = "supersecretjwtkey"  # hardcoded secret

def get_db():
    return sqlite3.connect(DB_PATH)

# ---------------- SQL Injection ----------------
@app.route('/login', methods=['GET'])
def login():
    username = request.args.get('username')
    password = request.args.get('password')

    conn = get_db()
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    print("[DEBUG] Executing:", query)

    try:
        cursor.execute(query)
        result = cursor.fetchone()
    except Exception as e:
        return str(e)

    if result:
        return jsonify({"status": "success"})
    return jsonify({"status": "fail"})

# ---------------- XSS ----------------
@app.route('/search')
def search():
    q = request.args.get('q')
    return f"""
    <html>
        <body>
            <h1>Search Results</h1>
            <p>You searched for: {q}</p>
        </body>
    </html>
    """

# ---------------- Command Injection ----------------
@app.route('/ping')
def ping():
    ip = request.args.get('ip')
    cmd = "ping -c 1 " + ip
    os.system(cmd)
    return "Ping executed"

# ---------------- File Read (Path Traversal) ----------------
@app.route('/read')
def read_file():
    filename = request.args.get('file')
    with open(filename, "r") as f:
        return f.read()

# ---------------- Debug Info Leak ----------------
@app.route('/debug')
def debug():
    return {
        "env": dict(os.environ),
        "secret": JWT_SECRET
    }

if __name__ == '__main__':
    app.run(debug=True, port=5000)