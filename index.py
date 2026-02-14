import tkinter as TK
from tkinter import messagebox

# main window
root = TK.Tk()
root.title = "BMI calculator"
root.geometry = ("300x250")

# function 
def calculate_bmi():
    try:
        weight = float(entry_weight.get())
        height = float(entry_height.get())
        
        if weight <= 0 or height <= 0:
            messagebox.showerror("Error", "Weight and height must be positive numbers.")
            return
        
        bmi = round(weight / (height ** 2), 2)
        
        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi < 25:
            category = "Normal weight"
        elif 25 <= bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"
        
        label_result.config(text=f"BMI: {bmi}\nCategory: {category}")
    
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")

# GUI
Label_weight = TK.Label(root, text="Enter weight (kg):")
Label_weight.pack()

entry_weight = TK.Entry(root)
entry_weight.pack()

label_height = TK.Label(root, text="Enter height (m):")
label_height.pack()

entry_height =TK.Entry(root)
entry_height.pack()

button_calc =TK.Button(root, text="Calculate BMI", command=calculate_bmi)
button_calc.pack()

label_result =TK.Label(root, text="")
label_result.pack()

root.mainloop()
