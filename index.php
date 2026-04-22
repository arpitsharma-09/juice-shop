<?php
$conn = mysqli_connect("localhost", "root", "root", "test");

// SQL Injection
$id = $_GET['id'];
$query = "SELECT * FROM users WHERE id = $id";
$result = mysqli_query($conn, $query);

// XSS
$name = $_GET['name'];
echo "<h1>Welcome " . $name . "</h1>";

// File inclusion
$page = $_GET['page'];
include($page);

// Secret
$secret = "stripe_live_secret_123";
?>