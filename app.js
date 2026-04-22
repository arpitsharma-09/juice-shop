const api = "http://localhost:5000";

// XSS
function search() {
  let input = document.getElementById("search").value;
  document.getElementById("output").innerHTML = "You searched: " + input;
}

// API call
function login() {
  let user = document.getElementById("user").value;
  let pass = document.getElementById("pass").value;

  fetch(api + "/login?username=" + user + "&password=" + pass)
    .then(res => res.json())
    .then(data => console.log(data));
}

// Hardcoded token
const TOKEN = "ghp_fakeGithubToken123456";