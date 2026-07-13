import random
import string
import tkinter as tk
from tkinter import messagebox

# ---------------- Functions ---------------- #

def generate_password():
    try:
        length = int(length_entry.get())

        if length < 4:
            messagebox.showerror("Error", "Password length must be at least 4.")
            return

        characters = ""

        if upper_var.get():
            characters += string.ascii_uppercase

        if lower_var.get():
            characters += string.ascii_lowercase

        if number_var.get():
            characters += string.digits

        if symbol_var.get():
            characters += string.punctuation

        if characters == "":
            messagebox.showerror("Error", "Select at least one character type.")
            return

        password = ''.join(random.choice(characters) for _ in range(length))

        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)

        # Password Strength
        if length < 8:
            strength_label.config(text="Strength: Weak", fg="red")
        elif length < 12:
            strength_label.config(text="Strength: Medium", fg="orange")
        else:
            strength_label.config(text="Strength: Strong", fg="green")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid password length.")


def copy_password():
    password = password_entry.get()

    if password == "":
        messagebox.showwarning("Warning", "Generate a password first.")
        return

    root.clipboard_clear()
    root.clipboard_append(password)

    messagebox.showinfo("Success", "Password copied to clipboard!")


def clear_fields():
    length_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)
    strength_label.config(text="")

# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Random Password Generator")
root.geometry("450x500")
root.resizable(False, False)
root.configure(bg="#E8F6F3")

title = tk.Label(
    root,
    text="Random Password Generator",
    font=("Arial",18,"bold"),
    bg="#E8F6F3",
    fg="blue"
)
title.pack(pady=15)

tk.Label(
    root,
    text="Password Length",
    font=("Arial",12),
    bg="#E8F6F3"
).pack()

length_entry = tk.Entry(root,width=20,font=("Arial",12))
length_entry.pack(pady=5)

upper_var = tk.IntVar(value=1)
lower_var = tk.IntVar(value=1)
number_var = tk.IntVar(value=1)
symbol_var = tk.IntVar(value=1)

tk.Checkbutton(
    root,
    text="Uppercase Letters",
    variable=upper_var,
    bg="#E8F6F3"
).pack(anchor="w", padx=100)

tk.Checkbutton(
    root,
    text="Lowercase Letters",
    variable=lower_var,
    bg="#E8F6F3"
).pack(anchor="w", padx=100)

tk.Checkbutton(
    root,
    text="Numbers",
    variable=number_var,
    bg="#E8F6F3"
).pack(anchor="w", padx=100)

tk.Checkbutton(
    root,
    text="Symbols",
    variable=symbol_var,
    bg="#E8F6F3"
).pack(anchor="w", padx=100)

tk.Button(
    root,
    text="Generate Password",
    bg="green",
    fg="white",
    font=("Arial",12),
    width=18,
    command=generate_password
).pack(pady=15)

password_entry = tk.Entry(root,width=35,font=("Arial",12))
password_entry.pack(pady=10)

tk.Button(
    root,
    text="Copy Password",
    bg="orange",
    font=("Arial",12),
    width=18,
    command=copy_password
).pack(pady=5)

tk.Button(
    root,
    text="Clear",
    bg="red",
    fg="white",
    font=("Arial",12),
    width=18,
    command=clear_fields
).pack(pady=5)

strength_label = tk.Label(
    root,
    text="",
    font=("Arial",12,"bold"),
    bg="#E8F6F3"
)
strength_label.pack(pady=15)

root.mainloop()