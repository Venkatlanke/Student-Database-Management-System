import mysql.connector


class StudentDBMS:

    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="sankar",
            database="student_db"
        )

        self.cursor = self.conn.cursor()

    # CREATE
    def add_student(self):

        try:
            sid = int(input("Enter Student ID: "))

            self.cursor.execute(
                "SELECT student_id FROM students WHERE student_id=%s",
                (sid,)
            )

            if self.cursor.fetchone():
                print("Student ID already exists!")
                return

            name = input("Enter Name: ").strip()

            if not name:
                print("Name cannot be empty")
                return

            branch = input("Enter Branch: ").strip()

            year = int(input("Enter Year (1-4): "))

            if year < 1 or year > 4:
                print("Year must be between 1 and 4")
                return

            cgpa = float(input("Enter CGPA (0-10): "))

            if cgpa < 0 or cgpa > 10:
                print("CGPA must be between 0 and 10")
                return

            query = """
            INSERT INTO students
            (student_id, name, branch, year, cgpa)
            VALUES (%s,%s,%s,%s,%s)
            """

            values = (sid, name, branch, year, cgpa)

            self.cursor.execute(query, values)
            self.conn.commit()

            print("Student Added Successfully!")

        except ValueError:
            print("Invalid Input!")

    # READ
    def view_students(self):

        self.cursor.execute("SELECT * FROM students")
        rows = self.cursor.fetchall()

        if not rows:
            print("No students found.")
            return

        print("\n" + "-" * 75)
        print(f"{'ID':<10}{'Name':<20}{'Branch':<15}{'Year':<10}{'CGPA':<10}")
        print("-" * 75)

        for row in rows:
            print(
                f"{row[0]:<10}"
                f"{row[1]:<20}"
                f"{row[2]:<15}"
                f"{row[3]:<10}"
                f"{row[4]:<10}"
            )

        print("-" * 75)

    # SEARCH
    def search_student(self):

        try:
            sid = int(input("Enter Student ID: "))

            query = "SELECT * FROM students WHERE student_id=%s"

            self.cursor.execute(query, (sid,))
            result = self.cursor.fetchone()

            if result:
                print("\nStudent Details")
                print("-" * 30)
                print("ID     :", result[0])
                print("Name   :", result[1])
                print("Branch :", result[2])
                print("Year   :", result[3])
                print("CGPA   :", result[4])
            else:
                print("Student Not Found")

        except ValueError:
            print("Invalid Student ID")

    # UPDATE
    def update_student(self):

        try:
            sid = int(input("Enter Student ID: "))

            new_cgpa = float(input("Enter New CGPA (0-10): "))

            if new_cgpa < 0 or new_cgpa > 10:
                print("CGPA must be between 0 and 10")
                return

            query = """
            UPDATE students
            SET cgpa=%s
            WHERE student_id=%s
            """

            self.cursor.execute(query, (new_cgpa, sid))
            self.conn.commit()

            if self.cursor.rowcount > 0:
                print("Student Updated Successfully!")
            else:
                print("Student ID not found")

        except ValueError:
            print("Invalid Input")

    # DELETE
    def delete_student(self):

        try:
            sid = int(input("Enter Student ID: "))

            query = """
            DELETE FROM students
            WHERE student_id=%s
            """

            self.cursor.execute(query, (sid,))
            self.conn.commit()

            if self.cursor.rowcount > 0:
                print("Student Deleted Successfully!")
            else:
                print("Student ID not found")

        except ValueError:
            print("Invalid Student ID")

    # MENU
    def menu(self):

        while True:

            print("\n")
            print("=" * 40)
            print("     STUDENT MANAGEMENT SYSTEM")
            print("=" * 40)

            print("1. Add Student")
            print("2. View Students")
            print("3. Search Student")
            print("4. Update Student")
            print("5. Delete Student")
            print("6. Exit")

            choice = input("Enter Choice: ")

            if choice == "1":
                self.add_student()

            elif choice == "2":
                self.view_students()

            elif choice == "3":
                self.search_student()

            elif choice == "4":
                self.update_student()

            elif choice == "5":
                self.delete_student()

            elif choice == "6":
                print("Thank you for using Student DBMS")
                break

            else:
                print("Invalid Choice!")

        self.cursor.close()
        self.conn.close()


# Main Program
app = StudentDBMS()
app.menu()