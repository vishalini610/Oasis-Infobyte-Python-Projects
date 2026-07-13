from tkinter import *
from tkinter import messagebox

# Function to calculate BMI
def calculate_bmi():
    try:
        name = entry_name.get()
        weight = float(entry_weight.get())
        height = float(entry_height.get())

        if name == "":
            messagebox.showerror("Error", "Please enter your name.")
            return

        if weight <= 0 or height <= 0:
            messagebox.showerror("Error", "Weight and Height must be greater than 0.")
            return

        bmi = weight / (height ** 2)

        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal Weight"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

        result.config(
            text=f"Name: {name}\n"
                 f"BMI: {bmi:.2f}\n"
                 f"Category: {category}"
        )

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")

# Function to clear fields
def clear_fields():
    entry_name.delete(0, END)
    entry_weight.delete(0, END)
    entry_height.delete(0, END)
    result.config(text="")

# Main Window
root = Tk()
root.title("BMI Calculator")
root.geometry("400x450")
root.resizable(False, False)
root.configure(bg="#E8F6F3")

# Heading
Label(
    root,
    text="BMI Calculator",
    font=("Arial", 20, "bold"),
    bg="#E8F6F3",
    fg="blue"
).pack(pady=15)

# Name
Label(root, text="Name", font=("Arial", 12), bg="#E8F6F3").pack()
entry_name = Entry(root, width=30, font=("Arial", 11))
entry_name.pack(pady=5)

# Weight
Label(root, text="Weight (kg)", font=("Arial", 12), bg="#E8F6F3").pack()
entry_weight = Entry(root, width=30, font=("Arial", 11))
entry_weight.pack(pady=5)

# Height
Label(root, text="Height (m)", font=("Arial", 12), bg="#E8F6F3").pack()
entry_height = Entry(root, width=30, font=("Arial", 11))
entry_height.pack(pady=5)

# Buttons
Button(
    root,
    text="Calculate BMI",
    font=("Arial", 12),
    bg="green",
    fg="white",
    width=15,
    command=calculate_bmi
).pack(pady=10)

Button(
    root,
    text="Clear",
    font=("Arial", 12),
    bg="red",
    fg="white",
    width=15,
    command=clear_fields
).pack()

# Result
result = Label(
    root,
    text="",
    font=("Arial", 13, "bold"),
    bg="#E8F6F3",
    fg="black"
)
result.pack(pady=20)

root.mainloop()