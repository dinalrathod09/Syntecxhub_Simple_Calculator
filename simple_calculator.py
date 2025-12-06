import tkinter as tk
from tkinter import *

root = tk.Tk()
root.title("Modern Calculator")
root.geometry("350x500")
root.resizable(False, False)
root.configure(bg="#1e1e1e")

expression = ""

def press(num):
    global expression
    expression += str(num)
    equation_label.config(text=expression)

def clear():
    global expression
    expression = ""
    equation_label.config(text=expression)

def equal():
    global expression
    try:
        total = str(eval(expression))
        equation_label.config(text=total)
        expression = total
    except:
        equation_label.config(text="Error")
        expression = ""

# Display
equation_label = Label(root, text="", font=("Calibri", 32), fg="white", bg="#1e1e1e", anchor="e")
equation_label.pack(fill="both", padx=10, pady=30)

# Button style helper
def create_button(text, row, col, bg="#2d2d2d", fg="white"):
    btn = Button(
        btn_frame,
        text=text,
        font=("Calibri", 18),
        width=5,
        height=2,
        bg=bg,
        fg=fg,
        activebackground="#444",
        activeforeground="white",
        command=lambda t=text: press(t) if t not in ["C", "="] else clear() if t == "C" else equal()
    )
    btn.grid(row=row, column=col, padx=5, pady=5)
    return btn

# Buttons Frame
btn_frame = Frame(root, bg="#1e1e1e")
btn_frame.pack()

buttons = [
    ["C", "/", "*", "-"],
    ["7", "8", "9", "+"],
    ["4", "5", "6", "="],
    ["1", "2", "3", "0"],
]

# Build buttons dynamically
for r, row in enumerate(buttons):
    for c, char in enumerate(row):
        if char == "=":
            create_button(char, r, c, bg="#ff8c00")
        elif char in ["C"]:
            create_button(char, r, c, bg="#e63946")
        else:
            create_button(char, r, c)

root.mainloop()
