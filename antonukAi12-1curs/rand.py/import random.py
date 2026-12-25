import random
secret_number = random.randint(1, 100)
print("Было загадано число от 1 до 100 его нужно угадать")
attempts = 0
while True:
    guess = int(input("Введите число: "))
    attempts += 1
    if guess < 1 or secret_number > 100:
        print("БОЛЬШЕ")
    elif guess > secret_number:
        print("МЕНЬШЕ")
    else:
        print("Угадал, число: ", guess, ". Попыток: ", attempts)
        break
