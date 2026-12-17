<?php
$host = getenv('DB_HOST') ?: 'db';
$db   = getenv('DB_NAME') ?: 'student_db';
$user = getenv('DB_USER') ?: 'student_user';
$pass = getenv('DB_PASS') ?: 'student_pass123';

$conn = new mysqli($host, $user, $pass, $db);
if ($conn->connect_error) {
    die("Database connection failed: " . $conn->connect_error);
}

if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['add_student'])) {
    $code  = trim($_POST['student_code'] ?? '');
    $name  = trim($_POST['full_name'] ?? '');
    $major = trim($_POST['major'] ?? '');

    if ($code !== '' && $name !== '' && $major !== '') {
        $stmt = $conn->prepare("INSERT INTO students (student_code, full_name, major) VALUES (?, ?, ?)");
        $stmt->bind_param("sss", $code, $name, $major);
        $stmt->execute();
        $stmt->close();
    }
    header("Location: index.php");
    exit;
}

if (isset($_GET['delete'])) {
    $id = (int)$_GET['delete'];
    $stmt = $conn->prepare("DELETE FROM students WHERE id = ?");
    $stmt->bind_param("i", $id);
    $stmt->execute();
    $stmt->close();
    header("Location: index.php");
    exit;
}

$result = $conn->query("SELECT * FROM students ORDER BY id DESC");
?>
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Student Management System</title>
  <style>
    body { font-family: Arial, sans-serif; max-width: 800px; margin: 40px auto; padding: 0 16px; background: #f8fafc; }
    h1 { color: #0f172a; }
    form { display: flex; gap: 10px; flex-wrap: wrap; background: #fff; padding: 16px; border-radius: 8px; box-shadow: 0 1px 4px rgba(0,0,0,0.08); margin-bottom: 24px; }
    input, button { padding: 10px 12px; border: 1px solid #cbd5e1; border-radius: 6px; font-size: 14px; }
    button { background: #2563eb; color: #fff; border: none; cursor: pointer; font-weight: bold; }
    button:hover { background: #1d4ed8; }
    table { width: 100%; border-collapse: collapse; background: #fff; border-radius: 8px; overflow: hidden; box-shadow: 0 1px 4px rgba(0,0,0,0.08); }
    th, td { padding: 12px; border-bottom: 1px solid #e2e8f0; text-align: left; }
    th { background: #0f172a; color: #fff; }
    a.del { color: #dc2626; text-decoration: none; font-weight: bold; }
  </style>
</head>
<body>
  <h1>Student Management System</h1>
  <form method="POST">
    <input type="text" name="student_code" placeholder="Student ID" required>
    <input type="text" name="full_name" placeholder="Full Name" required>
    <input type="text" name="major" placeholder="Major" required>
    <button type="submit" name="add_student">Add Student</button>
  </form>
  <table>
    <thead>
      <tr><th>ID</th><th>Student ID</th><th>Name</th><th>Major</th><th>Action</th></tr>
    </thead>
    <tbody>
      <?php while ($row = $result->fetch_assoc()): ?>
        <tr>
          <td><?= (int)$row['id'] ?></td>
          <td><?= htmlspecialchars($row['student_code']) ?></td>
          <td><?= htmlspecialchars($row['full_name']) ?></td>
          <td><?= htmlspecialchars($row['major']) ?></td>
          <td><a class="del" href="?delete=<?= (int)$row['id'] ?>" onclick="return confirm('Delete?')">Delete</a></td>
        </tr>
      <?php endwhile; ?>
    </tbody>
  </table>
</body>
</html>
