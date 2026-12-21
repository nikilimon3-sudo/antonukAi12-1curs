import tkinter as tk
from datetime import date
from datetime import datetime

# список месяцев
months = ["январь", "февраль", "март", "апрель", "май", "июнь",
        "июль", "август", "сентябрь", "октябрь", "ноябрь", "декабрь"]

# значения по умолчанию
default_values = ["120000", "7", "10000", "25000", "15000", "80", "2000000"]
texts = ["Доход в месяц (руб):", "Налог (%):", "Коммуналка (руб):",
        "Продукты (руб):", "Прочее (руб):",
        "Откладывать (% от остатка):", "Цель накопить (руб):"]

fields = []


def calculate():
    # берём числа из полей
    try:
        income = float(entry_income.get())
        tax_pct = float(entry_tax.get())
        utilities = float(entry_utilities.get())
        food = float(entry_food.get())
        other = float(entry_other.get())
        save_pct = float(entry_save.get())
        goal = float(entry_goal.get())
    except ValueError:
        result.insert(tk.END, "Ошибка: во всех полях должны быть числа!\n")
        return

    # считаем бюджет
    tax = income * tax_pct / 100
    leftover = income - tax - utilities - food - other
    saving = leftover * save_pct / 100
    free_money = leftover - saving

    result.insert(tk.END, "=== БЮДЖЕТ НА МЕСЯЦ ===\n\n")
    result.insert(tk.END, f"Доход:       {income:.0f} руб.\n")
    result.insert(tk.END, f"Налог:      -{tax:.0f} руб.\n")
    result.insert(tk.END, f"Коммуналка: -{utilities:.0f} руб.\n")
    result.insert(tk.END, f"Продукты:   -{food:.0f} руб.\n")
    result.insert(tk.END, f"Прочее:     -{other:.0f} руб.\n\n")
    result.insert(tk.END, f"Остаётся:    {leftover:.0f} руб.\n")
    result.insert(tk.END, f"Откладываем: {saving:.0f} руб.\n")
    result.insert(tk.END, f"Свободно:    {free_money:.0f} руб.\n\n")

    # если откладывать нечего, дальше не считаем
    if saving <= 0:
        result.insert(tk.END, "Накопить не получится: расходы больше дохода.\n")
        return

    # накопления по месяцам
    result.insert(tk.END, "=== НАКОПЛЕНИЯ ПО МЕСЯЦАМ ===\n\n")
    total = 0
    m = date.today().month - 1
    for i in range(12):
        total = total + saving
        result.insert(tk.END, f"  {months[(m + i) % 12]}: {total:.0f} руб.\n")
    result.insert(tk.END, f"\nЧерез год будет: {total:.0f} руб.\n\n")

    # цель
    if goal > 0:
        result.insert(tk.END, "=== ЦЕЛЬ ===\n\n")
        months_needed = goal / saving
        years = months_needed / 12
        result.insert(tk.END, f"Цель: {goal:.0f} руб.\n")
        result.insert(tk.END, f"Откладываем по {saving:.0f} руб. в месяц\n")
        result.insert(tk.END, f"Цель будет достигнута через {months_needed:.0f} мес "
                            f"({years:.1f} г.)\n")


def clear_all():
    # очищаем поля и результат
    result.delete("1.0", tk.END)
    entry_income.delete(0, tk.END)
    entry_income.insert(0, default_values[0])
    entry_tax.delete(0, tk.END)
    entry_tax.insert(0, default_values[1])
    entry_utilities.delete(0, tk.END)
    entry_utilities.insert(0, default_values[2])
    entry_food.delete(0, tk.END)
    entry_food.insert(0, default_values[3])
    entry_other.delete(0, tk.END)
    entry_other.insert(0, default_values[4])
    entry_save.delete(0, tk.END)
    entry_save.insert(0, default_values[5])
    entry_goal.delete(0, tk.END)
    entry_goal.insert(0, default_values[6])


# окно
window = tk.Tk()
window.title("Финансы студента")
window.geometry("700x700")

# заголовок
tk.Label(window, text="Мой бюджет", bg="#2563EB", fg="white",
        font=("Arial", 16, "bold")).pack(fill=tk.X, pady=10)

# поля ввода
tk.Label(window, text=texts[0]).pack()
entry_income = tk.Entry(window)
entry_income.insert(0, default_values[0])
entry_income.pack()

tk.Label(window, text=texts[1]).pack()
entry_tax = tk.Entry(window)
entry_tax.insert(0, default_values[1])
entry_tax.pack()

tk.Label(window, text=texts[2]).pack()
entry_utilities = tk.Entry(window)
entry_utilities.insert(0, default_values[2])
entry_utilities.pack()

tk.Label(window, text=texts[3]).pack()
entry_food = tk.Entry(window)
entry_food.insert(0, default_values[3])
entry_food.pack()

tk.Label(window, text=texts[4]).pack()
entry_other = tk.Entry(window)
entry_other.insert(0, default_values[4])
entry_other.pack()

tk.Label(window, text=texts[5]).pack()
entry_save = tk.Entry(window)
entry_save.insert(0, default_values[5])
entry_save.pack()

tk.Label(window, text=texts[6]).pack()
entry_goal = tk.Entry(window)
entry_goal.insert(0, default_values[6])
entry_goal.pack()

# кнопки
tk.Button(window, text="Рассчитать", command=calculate, bg="#2563EB", fg="White").pack(pady=5)
tk.Button(window, text="Очистить", command=clear_all, bg="#2563EB", fg="White").pack()

# результат
result = tk.Text(window, height=15, width=45)
result.pack(pady=10)

window.mainloop()
