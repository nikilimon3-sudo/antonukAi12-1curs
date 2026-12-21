import statistics

prices = [250, 300, 280, 250, 350, 320, 250, 290, 310, 300, 250, 340, 300, 270]

mean_price = statistics.mean(prices)

median_price = statistics.median(prices)

mode_price = statistics.mode(prices)

print(f"Средняя стоимость: {mean_price}")
print(f"медиальная стоимость: {median_price}")
print(f"Самая часто встречаемая стоимость: {mode_price}")