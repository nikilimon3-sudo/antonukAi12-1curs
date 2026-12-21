from datetime import datetime
text = input("Введите дату события (ДД.ММ.ГГГГ): ")
event = datetime.strptime(text, "%d.%m.%Y")
today = datetime.now()
difffffffffff = (event - today).days
if difffffffffff > 0:
    print(f"До события осталось {difffffffffff} дн.")
elif difffffffffff == 0:
    print("Событие сегодня!!!")
else:
    print("Дата уже прошла")