import tkinter as tk
import random

def change_color():
    r = random.randint(1, 200)
    g = random.randint(1, 200)
    b = random.randint(1, 200)
    color = f"#{r:02x}{g:02x}{b:02x}"
    
    window.configure(bg=color)
    label.configure(bg=color)

    number = random.randint(1, 200)
    label.configure(text=f"\nСлучайное число: {number}")

def reset_color():
    default_color = "#f0f0f0"
    window.configure(bg=default_color)
    label.configure(bg=default_color, text="Нажмите кнопку, чтобы сменить цвет")

window = tk.Tk()
window.title("Смена цвета")
window.geometry("600x700")


default_color = "#f0f0f0"
window.configure(bg=default_color)

label = tk.Label(window, text="Нажмите кнопку, чтобы сменить цвет",
                font=("Arial", 14),
                bg=default_color)
label.pack(pady=20)  

btn_change = tk.Button(window, text="Сменить цвет",
                    font=("Arial", 12),
                    command=change_color)
btn_change.pack(pady=10)

btn_reset = tk.Button(window, text="Сбросить цвет",
                    font=("Arial", 12),
                    command=reset_color)
btn_reset.pack(pady=5)

window.mainloop()
