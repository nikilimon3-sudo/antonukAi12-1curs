import tkinter as tk


window = tk.Tk()
window.title("AI SUS - Анкета участника")
window.geometry("400x580")
window.configure(bg="#0d1b2a")


title = tk.Label(window, text="AI SUS", font=("Arial", 26, "bold"),
                fg="#dc037a", bg="#0d1b2a")
title.pack(pady=(20, 0))

subtitle = tk.Label(window, text="Анкета участника", font=("Arial", 14),
                    fg="#c9d6e3", bg="#0d1b2a")
subtitle.pack(pady=(0, 20))

name_label = tk.Label(window, text="Ваше имя", font=("Arial", 12, "bold"),
                    fg="#e0e6ed", bg="#0d1b2a")
name_label.pack()
name_entry = tk.Entry(window, font=("Arial", 12), width=30,
                    bg="#1b2a41", fg="#e0e6ed", insertbackground="#e0e6ed")
name_entry.pack(pady=(3, 12), ipady=5)

age_label = tk.Label(window, text="Ваш возраст", font=("Arial", 12, "bold"),
                    fg="#e0e6ed", bg="#0d1b2a")
age_label.pack()
age_entry = tk.Entry(window, font=("Arial", 12), width=30,
                    bg="#1b2a41", fg="#e0e6ed", insertbackground="#e0e6ed")
age_entry.pack(pady=(3, 12), ipady=5)

ai_label = tk.Label(window, text="Интересующая область ИИ", font=("Arial", 12, "bold"),
                    fg="#e0e6ed", bg="#0d1b2a")
ai_label.pack()
ai_entry = tk.Entry(window, font=("Arial", 12), width=30,
                    bg="#1b2a41", fg="#e0e6ed", insertbackground="#e0e6ed")
ai_entry.pack(pady=(3, 12), ipady=5)


status = tk.Label(window, text="Заполните анкету и нажмите кнопку",
                font=("Arial", 11), fg="#8fa9c7",
                bg="#16263d", wraplength=280)
status.pack(pady=5, ipady=8, padx=30)



def send_form():
    
    name = name_entry.get()
    age = age_entry.get()
    area = ai_entry.get()

    if name == "" or age == "" or area == "":
        status.config(text="Заполните все инфу!", fg="#e57373")
    elif name == "Женя" or age == "12" or area == "Гав":
        status.config(text="СИСТЕМА ЗАБЛОКИРОВАНА ТЫ ЖЕНЯ!!!!", fg="Red")
        
    else:
        status.config(text="АНКЕТА ПРИНЯТА!\n\nИмя: " + name +
                        "\nВозраст: " + age + "\nОбласть ИИ: " + area,
                    fg="#7ee787")



def clear_form():

    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    ai_entry.delete(0, tk.END)
    status.config(text="Заполни анкету БЫСТРО!!!", fg="#8fa9c7")


send_btn = tk.Button(window, text="ОТПРАВИТЬ АНКЕТУ", font=("Arial", 12, "bold"),
                    bg="#dc037a", fg="white", width=25, command=send_form)
send_btn.pack(pady=(15, 8), ipady=6)

clear_btn = tk.Button(window, text="Очистить все!", font=("Arial", 12),
                    bg="#2c3e50", fg="#c9d6e3", width=25, command=clear_form)
clear_btn.pack(pady=(0, 15), ipady=5)


window.mainloop()