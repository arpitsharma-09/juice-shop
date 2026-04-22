🔴 1. SQL Injection (Node.js example)
app.get('/user', (req, res) => {
  const username = req.query.username;

  const query = "SELECT * FROM users WHERE username = '" + username + "'";

  db.query(query, (err, result) => {
    if (err) throw err;
    res.send(result);
  });
});
❌ Problem:

User input is directly added into the SQL query.

⚠️ Attack Example:
/user?username=' OR '1'='1

This can bypass authentication or dump data.

🔴 2. Cross-Site Scripting (XSS)
<input type="text" id="name">
<button onclick="show()">Submit</button>

<p id="output"></p>

<script>
function show() {
  var name = document.getElementById("name").value;
  document.getElementById("output").innerHTML = "Hello " + name;
}
</script>
❌ Problem:

User input is directly inserted into HTML (innerHTML).

⚠️ Attack Example:
<script>alert('XSS')</script>

This will execute JavaScript in the victim's browser.

🔴 3. Command Injection (Python example)
import os
from flask import request

@app.route('/ping')
def ping():
    ip = request.args.get('ip')
    os.system("ping -c 1 " + ip)
    return "Done"
❌ Problem:

User input is directly used in a system command.

⚠️ Attack Example:
/ping?ip=127.0.0.1; ls

This can execute additional system commands.

🛡️ Quick Fix Ideas:
SQL → Use parameterized queries / prepared statements
XSS → Use escaping / textContent instead of innerHTML
Command Injection → Use safe APIs & input validation
