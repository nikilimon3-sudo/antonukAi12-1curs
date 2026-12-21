from datetime import datetime

now = datetime.now()
formatted_date = now.strftime("%d.%m.%Y")
formatted_time = now.strftime("%H.%M.%S")
print("Сегодня " + formatted_date)
print("Время " + formatted_time)

