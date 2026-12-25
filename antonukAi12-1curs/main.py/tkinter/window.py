import tkinter as tk
def on_button_click():
    label.config(text="Ты нажал на кнопку!!!!")

window = tk.Tk()
window.title("Окошко")
window.geometry("400x800")
label = tk.Label(window, text="Нажми кнопку ниже", font=("Arial", 14))
label.pack(pady=20)

button = tk.Button(window, text="Нажми", command=on_button_click)
button.pack(pady=10)

window.mainloop()