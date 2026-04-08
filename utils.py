import os

API_KEY = "sk_live_ABC123SECRET"

def run_command(cmd):
    return os.popen(cmd).read()  # command injection risk

def log_data(data):
    with open("../logs/app.log", "a") as f:
        f.write(data + "\n")