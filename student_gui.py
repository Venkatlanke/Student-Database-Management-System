import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="sankar",
    database="student_db"
)

cursor = conn.cursor()

from tkinter import messagebox

def clear_fields():
    id_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    branch_entry.delete(0, tk.END)
    year_entry.delete(0, tk.END)
    cgpa_entry.delete(0, tk.END)

def select_record(event):

    selected = tree.focus()

    if not selected:
        return

    values = tree.item(selected, "values")

    clear_fields()

    id_entry.insert(0, values[0])
    name_entry.insert(0, values[1])
    branch_entry.insert(0, values[2])
    year_entry.insert(0, values[3])
    cgpa_entry.insert(0, values[4])

def add_student():

    try:
        sid = int(id_entry.get())
        name = name_entry.get().strip()
        branch = branch_entry.get().strip()
        year = int(year_entry.get())
        cgpa = float(cgpa_entry.get())

        if year < 1 or year > 4:
            messagebox.showerror(
                "Error",
                "Year must be between 1 and 4"
            )
            return

        if cgpa < 0 or cgpa > 10:
            messagebox.showerror(
                "Error",
                "CGPA must be between 0 and 10"
            )
            return

        if not name:
            messagebox.showerror(
                "Error",
                "Name cannot be empty"
            )
            return

        cursor.execute(
            "SELECT * FROM students WHERE student_id=%s",
            (sid,)
        )

        if cursor.fetchone():
            messagebox.showerror(
                "Error",
                "Student ID already exists"
            )
            return

        query = """
        INSERT INTO students
        (student_id, name, branch, year, cgpa)
        VALUES (%s,%s,%s,%s,%s)
        """

        values = (sid, name, branch, year, cgpa)

        cursor.execute(query, values)
        conn.commit()

        messagebox.showinfo(
            "Success",
            "Student Added Successfully"
        )

        clear_fields()
        view_students()

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )

def search_student():

    try:
        sid = int(id_entry.get())

        query = """
        SELECT *
        FROM students
        WHERE student_id=%s
        """

        cursor.execute(query, (sid,))

        result = cursor.fetchone()

        if result:

            name_entry.delete(0, tk.END)
            branch_entry.delete(0, tk.END)
            year_entry.delete(0, tk.END)
            cgpa_entry.delete(0, tk.END)

            name_entry.insert(0, result[1])
            branch_entry.insert(0, result[2])
            year_entry.insert(0, result[3])
            cgpa_entry.insert(0, result[4])

        else:
            messagebox.showerror(
                "Not Found",
                "Student not found"
            )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Enter valid Student ID"
        )

def update_student():

    try:
        sid = int(id_entry.get())
        name = name_entry.get().strip()
        branch = branch_entry.get().strip()
        year = int(year_entry.get())
        cgpa = float(cgpa_entry.get())
        if cgpa < 0 or cgpa > 10:
           messagebox.showerror(
               "Error",
               "CGPA must be between 0 and 10"
           )
           return

        query = """
        UPDATE students
        SET name=%s,
            branch=%s,
            year=%s,
            cgpa=%s
        WHERE student_id=%s
        """

        values = (
            name,
            branch,
            year,
            cgpa,
            sid
        )

        print("Adding:", values)
        cursor.execute(query, values)
        conn.commit()

        if cursor.rowcount > 0:
            messagebox.showinfo(
                "Success",
                "Student Updated Successfully"
            )
            view_students()
        else:
            messagebox.showerror(
                "Error",
                "Student ID not found"
            )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Invalid Input"
        )

def delete_student():

    confirm = messagebox.askyesno(
       "Confirm Delete",
       "Are you sure you want to delete this student?"
    )

    if not confirm:
       return

    try:
        sid = int(id_entry.get())

        query = """
        DELETE FROM students
        WHERE student_id=%s
        """

        cursor.execute(query, (sid,))
        conn.commit()

        if cursor.rowcount > 0:

            messagebox.showinfo(
                "Success",
                "Student Deleted Successfully"
            )
            clear_fields()
            view_students()

            id_entry.delete(0, tk.END)
            name_entry.delete(0, tk.END)
            branch_entry.delete(0, tk.END)
            year_entry.delete(0, tk.END)
            cgpa_entry.delete(0, tk.END)

        else:
            messagebox.showerror(
                "Error",
                "Student ID not found"
            )

    except ValueError:
        messagebox.showerror(
            "Error",
            "Enter a valid Student ID"
        )

def view_students():

    for item in tree.get_children():
        tree.delete(item)

    cursor.execute("SELECT * FROM students")

    rows = cursor.fetchall()

    for row in rows:
        tree.insert(
            "",
            tk.END,
            values=row
        )

root = tk.Tk()

root.title("Student Data Management System")
root.geometry("900x600")

# Student ID
tk.Label(root, text="Student ID").grid(row=0, column=0, padx=10, pady=10)

id_entry = tk.Entry(root)
id_entry.grid(row=0, column=1)

# Name
tk.Label(root, text="Name").grid(row=1, column=0, padx=10, pady=10)

name_entry = tk.Entry(root)
name_entry.grid(row=1, column=1)

# Branch
tk.Label(root, text="Branch").grid(row=2, column=0, padx=10, pady=10)

branch_entry = tk.Entry(root)
branch_entry.grid(row=2, column=1)

# Year
tk.Label(root, text="Year").grid(row=3, column=0, padx=10, pady=10)

year_entry = tk.Entry(root)
year_entry.grid(row=3, column=1)

# CGPA
tk.Label(root, text="CGPA").grid(row=4, column=0, padx=10, pady=10)

cgpa_entry = tk.Entry(root)
cgpa_entry.grid(row=4, column=1)

# Buttons
add_btn = tk.Button(
    root,
    text="Add Student",
    command=add_student
)
add_btn.grid(row=5, column=0, padx=10, pady=20)

search_btn = tk.Button(
    root,
    text="Search",
    command=search_student
)
search_btn.grid(row=5, column=1, padx=10)

update_btn = tk.Button(
    root,
    text="Update",
    command=update_student
)

update_btn.grid(row=5, column=2, padx=10)

delete_btn = tk.Button(
    root,
    text="Delete",
    command=delete_student
)

delete_btn.grid(row=5, column=3, padx=10)

button_frame = tk.Frame(root)
button_frame.grid(row=5, column=0, columnspan=5, pady=20)

tree = ttk.Treeview(
    root,
    columns=("ID", "Name", "Branch", "Year", "CGPA"),
    show="headings"
)

style = ttk.Style()
style.configure("Treeview", rowheight=25)

tree.heading("ID", text="ID")
tree.heading("Name", text="Name")
tree.heading("Branch", text="Branch")
tree.heading("Year", text="Year")
tree.heading("CGPA", text="CGPA")

tree.column("ID", width=120, anchor="center")
tree.column("Name", width=150, anchor="center")
tree.column("Branch", width=120, anchor="center")
tree.column("Year", width=80, anchor="center")
tree.column("CGPA", width=100, anchor="center")

tree.grid(
    row=6,
    column=0,
    columnspan=5,
    padx=10,
    pady=20
)
tree.bind(
    "<ButtonRelease-1>",
    select_record
)

view_btn = tk.Button(
    button_frame,
    text="View All",
    command=view_students
)

view_btn.pack(side=tk.LEFT, padx=10)

scrollbar = ttk.Scrollbar(root, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)

scrollbar.grid(row=6, column=5, sticky="ns")

view_students()
root.mainloop()