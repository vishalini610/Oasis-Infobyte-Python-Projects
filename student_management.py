import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# ---------------- DATABASE ---------------- #

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    course TEXT NOT NULL
)
""")
conn.commit()

# ---------------- FUNCTIONS ---------------- #

def show_students():
    tree.delete(*tree.get_children())

    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    for row in rows:
        tree.insert("", tk.END, values=row)


def add_student():
    name = name_entry.get()
    age = age_entry.get()
    course = course_entry.get()

    if name == "" or age == "" or course == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    cursor.execute(
        "INSERT INTO students(name,age,course) VALUES(?,?,?)",
        (name, age, course)
    )
    conn.commit()

    messagebox.showinfo("Success", "Student Added Successfully!")

    clear_fields()
    show_students()


def select_student(event):
    selected = tree.focus()

    if selected:
        values = tree.item(selected, "values")

        name_entry.delete(0, tk.END)
        age_entry.delete(0, tk.END)
        course_entry.delete(0, tk.END)

        name_entry.insert(0, values[1])
        age_entry.insert(0, values[2])
        course_entry.insert(0, values[3])


def update_student():
    selected = tree.focus()

    if not selected:
        messagebox.showerror("Error", "Select a student first!")
        return

    values = tree.item(selected, "values")
    student_id = values[0]

    cursor.execute(
        """
        UPDATE students
        SET name=?, age=?, course=?
        WHERE id=?
        """,
        (
            name_entry.get(),
            age_entry.get(),
            course_entry.get(),
            student_id
        )
    )

    conn.commit()

    messagebox.showinfo("Success", "Student Updated!")

    clear_fields()
    show_students()


def delete_student():
    selected = tree.focus()

    if not selected:
        messagebox.showerror("Error", "Select a student first!")
        return

    values = tree.item(selected, "values")

    cursor.execute(
        "DELETE FROM students WHERE id=?",
        (values[0],)
    )

    conn.commit()

    messagebox.showinfo("Success", "Student Deleted!")

    clear_fields()
    show_students()


def search_student():
    keyword = search_entry.get()

    tree.delete(*tree.get_children())

    cursor.execute(
        "SELECT * FROM students WHERE name LIKE ?",
        ('%' + keyword + '%',)
    )

    rows = cursor.fetchall()

    for row in rows:
        tree.insert("", tk.END, values=row)


def clear_fields():
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    course_entry.delete(0, tk.END)
    search_entry.delete(0, tk.END)


# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Student Management System")
root.geometry("900x600")
root.configure(bg="#f0f8ff")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Student Management System",
    font=("Arial", 22, "bold"),
    bg="#f0f8ff",
    fg="blue"
)
title.pack(pady=10)

frame = tk.Frame(root, bg="#f0f8ff")
frame.pack()

tk.Label(frame, text="Name", bg="#f0f8ff",
         font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=10)

name_entry = tk.Entry(frame, width=30)
name_entry.grid(row=0, column=1)

tk.Label(frame, text="Age", bg="#f0f8ff",
         font=("Arial", 12)).grid(row=1, column=0)

age_entry = tk.Entry(frame, width=30)
age_entry.grid(row=1, column=1)

tk.Label(frame, text="Course", bg="#f0f8ff",
         font=("Arial", 12)).grid(row=2, column=0)

course_entry = tk.Entry(frame, width=30)
course_entry.grid(row=2, column=1)

# Buttons

button_frame = tk.Frame(root, bg="#f0f8ff")
button_frame.pack(pady=15)

tk.Button(
    button_frame,
    text="Add",
    width=12,
    bg="green",
    fg="white",
    command=add_student
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="Update",
    width=12,
    bg="orange",
    fg="white",
    command=update_student
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame,
    text="Delete",
    width=12,
    bg="red",
    fg="white",
    command=delete_student
).grid(row=0, column=2, padx=5)

tk.Button(
    button_frame,
    text="Clear",
    width=12,
    command=clear_fields
).grid(row=0, column=3, padx=5)

# Search

search_frame = tk.Frame(root, bg="#f0f8ff")
search_frame.pack(pady=10)

tk.Label(search_frame,
         text="Search Name",
         bg="#f0f8ff").pack(side=tk.LEFT)

search_entry = tk.Entry(search_frame, width=30)
search_entry.pack(side=tk.LEFT, padx=10)

tk.Button(
    search_frame,
    text="Search",
    command=search_student
).pack(side=tk.LEFT)

tk.Button(
    search_frame,
    text="Show All",
    command=show_students
).pack(side=tk.LEFT, padx=10)

# Table

tree = ttk.Treeview(
    root,
    columns=("ID", "Name", "Age", "Course"),
    show="headings",
    height=12
)

tree.heading("ID", text="ID")
tree.heading("Name", text="Name")
tree.heading("Age", text="Age")
tree.heading("Course", text="Course")

tree.column("ID", width=60, anchor="center")
tree.column("Name", width=250)
tree.column("Age", width=100, anchor="center")
tree.column("Course", width=250)

tree.pack(pady=20)

tree.bind("<ButtonRelease-1>", select_student)

show_students()

root.mainloop()