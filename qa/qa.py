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
