from database import create_tables, get_connection

class Student:

    @staticmethod
    def student_grade(marks):

        if marks > 90:
            return "A+"
        elif 80 < marks <= 90:
            return "A"
        elif 70 < marks <= 80:
            return "B+"
        elif 60 < marks <= 70:
            return "B"
        elif 50 < marks <= 60:
            return "C+"
        elif 40 < marks <= 50:
            return "C"
        else:
            return "D"

    @classmethod
    def student_roll_exists(cls, roll):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM students WHERE roll_number=?",
            (roll,)
        )

        student = cursor.fetchone()

        conn.close()

        return student is not None

    @classmethod
    def add_students(cls):

        name = input("Enter student name: ")
        roll_number = input("Enter student roll number: ")

        if cls.student_roll_exists(roll_number):
            print("Roll Number already taken")
            return

        try:

            marks = int(
                input("Enter student marks (0-100): ")
            )

            if not (0 <= marks <= 100):
                print("Please Provide Marks 0 to 100")
                return

            is_pass = "Fail"
            grade = "F"

            if marks >= 30:
                is_pass = "Pass"
                grade = cls.student_grade(marks)

            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("""
            INSERT INTO students
            (name, roll_number, marks, result, grade)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                name,
                roll_number,
                marks,
                is_pass,
                grade
            ))

            conn.commit()
            conn.close()

            print(
                f"Student {name} added successfully!"
            )

        except ValueError:
            print(
                "Invalid input! Please enter numbers only for marks."
            )

    @classmethod
    def update_student_marks(cls):

        roll = input(
            "Enter student roll number to update marks: "
        )

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM students WHERE roll_number=?",
            (roll,)
        )

        student = cursor.fetchone()

        if student is None:
            print("Student not found.")
            conn.close()
            return

        try:

            new_marks = int(
                input("Enter new marks (0-100): ")
            )

            if not (0 <= new_marks <= 100):
                print("Please Provide Marks 0 to 100")
                conn.close()
                return

            new_result = "Fail"
            new_grade = "F"

            if new_marks >= 30:
                new_result = "Pass"
                new_grade = cls.student_grade(
                    new_marks
                )

            cursor.execute("""
            UPDATE students
            SET marks=?,
                result=?,
                grade=?
            WHERE roll_number=?
            """,
            (
                new_marks,
                new_result,
                new_grade,
                roll
            ))

            conn.commit()
            conn.close()

            print(
                "Marks updated successfully!"
            )

        except ValueError:
            print(
                "Invalid input! Please enter numbers only for marks."
            )

    @classmethod
    def show_all_students(cls):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM students"
        )

        students = cursor.fetchall()

        conn.close()

        if len(students) == 0:
            print("No students found.")
            return

        for student in students:

            print(
                f"\n-----Student Roll No.{student[2]} Details-----"
            )
            print(f"Name: {student[1]}")
            print(f"Roll Number: {student[2]}")
            print(f"Marks: {student[3]}")
            print(f"Result: {student[4]}")
            print(f"Grade: {student[5]}")

def menu():

    while True:

        print(
            "\n================ Student Management System ================"
        )

        print("1. Add Student")
        print("2. Update Marks")
        print("3. Show All Students")
        print("4. Exit")

        choice = input(
            "Enter your option (1-4): "
        )

        if choice == "1":
            Student.add_students()

        elif choice == "2":
            Student.update_student_marks()

        elif choice == "3":
            Student.show_all_students()

        elif choice == "4":
            print(
                "Exiting Student Management System. Goodbye!"
            )
            break

        else:
            print(
                "Invalid choice. Please try again."
            )

create_tables()
menu()