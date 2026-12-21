from datetime import datetime
d1 = input("Введите первую дату (ДД.ММ.ГГГГ) :")
d2 = input("Введите первую дату (ДД.ММ.ГГГГ) :")
date1 = datetime.strptime(d1, "%d.%m.%Y")
date2 = datetime.strptime(d2, "%d.%m.%Y")
if date1 > date2:
    time = (date1 - date2).days
else:
    time = (date2 - date1).days
print(f"Между датами  {time} дн.")