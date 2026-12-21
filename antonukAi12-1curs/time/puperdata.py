from datetime import datetime
text = input("Введите дату рождения (ДД.ММ.ГГГГ) : ")
birthday = datetime.strptime(text, "%d.%m.%Y")
today = datetime.now()
years = today.year - birthday.year 
if (today.month, today.day) < (birthday.month , birthday.day):
    years -= 1
months = today.month - birthday.month
if months < 0:
    months += 12
elif months == 0 and today.day < birthday.day:
    months = 0
if today.day >= birthday.day:
    days = today.day - birthday.day
else:
    if today.month == 1:
        prev_month , prev_year = 12, today.year - 1
    else:
        prev_month, prev_year = today.month - 1, today.year 
        days_in_prev_month = (datetime(prev_year, prev_month + 1, 1) - datetime(prev_year, prev_month, 1)).days
        days = days_in_prev_month - birthday.day + today
        
print(f"Лет: {years}, месяцев: {months}, дней: {days}")