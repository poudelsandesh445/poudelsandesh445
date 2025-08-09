import tkinter as tk
from datetime import date

def calculate_age():
    try:
        birth_year = int(entry.get())
        current_year = date.today().year
        age = current_year - birth_year

        if age < 0:
            result_label.config(text="Please enter a valid year.")
        else:
            result = f"You are {age} years old."
            if age < 18:
                result += " You are a minor."
            else:
                result += " You are an adult."
            result_label.config(text=result)

    except ValueError:
        result_label.config(text="Please enter a valid number.")

root = tk.Tk()
root.title("Age Calculator App")
root.geometry("350x200") 

title_label = tk.Label(root, text="Enter your birth year (YYYY):", font=("Arial", 12))
title_label.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 12))
entry.pack()

calculate_button = tk.Button(root, text="Calculate Age", command=calculate_age, font=("Arial", 12))
calculate_button.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack()
root.mainloop()

