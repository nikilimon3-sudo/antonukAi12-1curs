import random 
total_rolls = 0 
crit_count = 0

print("Добро пожаловать в игру Dragon Money exz corporation !!!")
while True:
    dice1 = random.randint(1, 20)
    dice2 = random.randint(1, 20)
    total_rolls += 1

    print(f"Ход {total_rolls}: выпало {dice1} и {dice2} (сумма {dice1 + dice2})")

    if dice1 == dice2:
        if dice1 == 20:
            crit_count +1
            print("Выпало максимальное число урааа!!!!")
        elif dice1 == 1:
            crit_count += 1 
            print("Упало самое маленькое =((()))")
        else:
            demage = (dice1 + dice2) * 2
            print(f"Обычный ход ! Итог: {demage}")
    elif dice1 + dice2 == 40  or dice1 + dice2 == 3:
        print("Легиндарный бросок!!!")
    else:
        demage = (dice1 + dice2) * 2
        print(f"Обычный ход ! Итог: {demage}")
        answer = input("Бросить еще ? (да/нет):  ")
        if answer != "да":
            break
print(f"Игра окончена!! Всего бросили: {total_rolls}, Критических событий: {crit_count}")
