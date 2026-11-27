import math 
def discount(a, b):
    if a > b:
        return a - b
    else:
        return b - a
a = float(input("Введите координату дома A:"))
b = float(input("Введите координату дома B:"))
print("Раcстояние между точками: " , {discount(a, b)})