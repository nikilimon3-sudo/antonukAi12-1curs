import statistics
sleep = [8.5, 4.0, 7.0, 8.0, 6.5, 8.0, 9.0, 8.5, 7.0, 9.0 ]
sleep_s = statistics.mean(sleep)
print("Среднее время сна:", sleep_s)
if 7 <= sleep_s <= 9:
    print("Хватает сна")
else:
    print("Сна не хватает")
print("Десперсия сна", statistics.variance(sleep))

