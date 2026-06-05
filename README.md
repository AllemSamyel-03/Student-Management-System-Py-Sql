# 🎓 Student Management System

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)
![SQLite](https://img.shields.io/badge/SQLite-Database-green?style=for-the-badge&logo=sqlite)
![OOP](https://img.shields.io/badge/OOP-Concepts-orange?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

A Python-based Student Management System with SQLite database integration for managing student records, marks, grades, and results.

</div>

---

# 📖 Overview

The **Student Management System** is a console-based application developed using **Python** and **SQLite**. It allows users to manage student records efficiently by storing data permanently in a database.

This project demonstrates practical implementation of:

- Object-Oriented Programming (OOP)
- Database Integration
- SQL Operations
- Input Validation
- CRUD Operations
- Python Best Practices

The system automatically calculates grades and pass/fail status based on student marks and stores all information in an SQLite database.

---

# ✨ Features

### 👨‍🎓 Student Management

- Add new students
- Store student details permanently
- Unique roll number validation
- View all students

### 📊 Academic Management

- Enter student marks
- Update marks anytime
- Automatic grade generation
- Automatic pass/fail evaluation

### 🗄 Database Features

- SQLite database integration
- Persistent data storage
- Automatic table creation
- Data retrieval using SQL queries

### 🛡 Validation & Error Handling

- Duplicate roll number prevention
- Marks range validation (0–100)
- Invalid input handling
- Student existence verification

---

# 🛠 Technologies Used

| Technology | Purpose                   |
| ---------- | ------------------------- |
| Python     | Core Programming Language |
| SQLite     | Database Storage          |
| SQL        | Data Operations           |
| OOP        | Application Design        |
| Git        | Version Control           |
| GitHub     | Repository Hosting        |

---

# 📂 Project Structure

```text
Student-Management-System/
│
├── index.py
├── database.py
├── student_management.db
├── README.md
├── .gitignore
├── requirements.txt
└── LICENSE
```

---

# 🗃 Database Design

## Database Name

```text
student_management.db
```

## Table: students

| Column Name | Data Type | Description        |
| ----------- | --------- | ------------------ |
| id          | INTEGER   | Primary Key        |
| name        | TEXT      | Student Name       |
| roll_number | TEXT      | Unique Roll Number |
| marks       | INTEGER   | Student Marks      |
| result      | TEXT      | Pass / Fail        |
| grade       | TEXT      | Student Grade      |

---

# 🎯 Grading System

| Marks Range | Grade |
| ----------- | ----- |
| 91 - 100    | A+    |
| 81 - 90     | A     |
| 71 - 80     | B+    |
| 61 - 70     | B     |
| 51 - 60     | C+    |
| 41 - 50     | C     |
| 0 - 40      | D     |

## Result Criteria

| Marks | Result |
| ----- | ------ |
| ≥ 30  | Pass   |
| < 30  | Fail   |

---

# ⚙️ Installation Guide

## 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/student-management-system.git
```

## 2️⃣ Navigate to Project Directory

```bash
cd StudentManagementSystemPythonAndSql
```

## 3️⃣ Run the Application

```bash
python index.py
```

---

# 🚀 Usage

After running the application, the following menu appears:

```text
================ Student Management System ================

1. Add Student
2. Update Marks
3. Show All Students
4. Exit
```

---

## Add Student

```text
Enter student name: John
Enter student roll number: 101
Enter student marks (0-100): 85

Student John added successfully!
```

---

## Update Marks

```text
Enter student roll number to update marks: 101
Enter new marks (0-100): 95

Marks updated successfully!
```

---

## Show All Students

```text
-----Student Roll No.101 Details-----

Name: John
Roll Number: 101
Marks: 95
Result: Pass
Grade: A+
```

---

# 🧠 OOP Concepts Implemented

### Class

```python
Student
```

### Instance Methods

```python
update_results()
show_details()
```

### Static Method

```python
student_grade()
```

### Class Methods

```python
student_roll_exists()
add_students()
find_student_by_roll()
update_student_marks()
show_all_students()
```

---

# 📋 SQL Operations Used

### Create Table

```sql
CREATE TABLE students
```

### Insert Data

```sql
INSERT INTO students
```

### Retrieve Data

```sql
SELECT * FROM students
```

### Update Data

```sql
UPDATE students
```

### Search Student

```sql
SELECT * FROM students
WHERE roll_number = ?
```

---

# 🔒 Input Validation

The application validates:

✅ Duplicate roll numbers

✅ Marks between 0 and 100

✅ Numeric inputs only

✅ Student existence before updates

✅ Empty database checks

---

# 📸 Screenshots

### Main Menu

```text
[ Add Screenshot Here ]
```

### Add Student

```text
[ Add Screenshot Here ]
```

### View Students

```text
[ Add Screenshot Here ]
```

---

# 📈 Future Enhancements

### Planned Features

- Delete Student
- Search Student
- Export to CSV
- Import from CSV
- Student Statistics
- Top Scorer Analysis
- Attendance Management
- Login Authentication
- GUI using Tkinter
- Flask Web Application
- Django Web Application
- REST API Integration

---

# 🎓 Learning Outcomes

This project helped in understanding:

- Python Programming
- Object-Oriented Programming
- SQLite Database Management
- SQL Queries
- CRUD Operations
- Error Handling
- Git & GitHub Workflow

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit changes

```bash
git commit -m "Added new feature"
```

4. Push changes

```bash
git push origin feature-name
```

5. Open a Pull Request

---

# 👨‍💻 Author

## Allem Samyel

### Connect With Me

- GitHub: https://github.com/yourusername
- LinkedIn: https://linkedin.com/in/yourprofile

---

# ⭐ Support

If you found this project useful:

⭐ Star this repository

🍴 Fork the repository

📢 Share it with others

---

# 📜 License

This project is licensed under the MIT License.

---

<div align="center">

### 🚀 Built with Python & SQLite

**Student Management System**

</div>
