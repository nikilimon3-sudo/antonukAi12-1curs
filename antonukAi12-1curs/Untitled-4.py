def convert_minutes(minutes):
    hours = minutes // 60
    remaining_minutes = minutes % 60
    print(f"{minutes} минут = {hours} ч {remaining_minutes} мин")

minutes = int(input())
convert_minutes(minutes)
