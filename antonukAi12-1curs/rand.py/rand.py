# import random
# num = random.randint(10, 20)
# print(num)
#import random
#def dicee():
#    dice = random.randint(1,6)
#    print("Выпало число: " , dice)
#dicee()
import random 
def moneta():
    moneta = ["Орел", "Решка"]
    print("Выпала: ", random.choice(moneta))
moneta()