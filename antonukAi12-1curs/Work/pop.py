import secrets
def welcome():
    for i in range(2):
        print("Привет")
        print("Привет")
        print("Привет")
def greet(name):
    print(f"Привет {name}")

def square(number):
    print(number**2)

def rectangel_area(w, h):
    print(w*h)

def convert_minutes(minutes):
    print(f"{minutes//60} ч {minutes%60} мин")

welcome()
greet(input())
square(int(input()))
rectangel_area(int(input()), int(input()))
convert_minutes(int(input()))

while True:
    b = secrets.token_hex(1000000)
    print(b)