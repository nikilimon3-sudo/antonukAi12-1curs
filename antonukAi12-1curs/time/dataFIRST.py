from datetime import datetime , timedelta
days = int(input("Введите количество дней: "))
today = datetime.now()
future = today + timedelta()
print(f"Через {days} дней будет {future.strftime("%d.%m.%Y")}")