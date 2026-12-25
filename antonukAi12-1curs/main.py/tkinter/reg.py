import tkinter as tk
from tkinter import messagebox

def register():
    name = entry_name.get().strip()
    email = entry_email.get().strip()

    if not name or not email:
        messagebox.showwarning("Внимание", "Пожалуйста, заполните все поля!")
        return


    messagebox.showinfo("Успех", f"Спасибо, {name}!\nВаша почта: {email}\nРегистрация завершена.")

root = tk.Tk()
root.title("Форма регистрации")
root.geometry("300x250")


label_title = tk.Label(root, text="Регистрация", font=("Arial", 16, "bold"))
label_title.pack(pady=15)


label_name = tk.Label(root, text="Имя:")
label_name.pack()
entry_name = tk.Entry(root, width=30)
entry_name.pack(pady=5)


label_email = tk.Label(root, text="Email:")
label_email.pack()
entry_email = tk.Entry(root, width=30)
entry_email.pack(pady=5)


btn_register = tk.Button(root, text="Зарегистрироваться", command=register, bg="#dddddd")
btn_register.pack(pady=15)

root.mainloop()
