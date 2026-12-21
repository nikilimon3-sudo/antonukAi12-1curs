import statistics

t = [60, 90, 120, 110, 80, 85]
def road_time(t):
    return statistics.mean(t), statistics.median(t)

avd, med = road_time(t)
print("Среднее время дороги:", avd)
print("Медиана: ", med)
