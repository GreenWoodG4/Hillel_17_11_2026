money = input('Enter the values: ').replace(',','.')
cents = round(float(money) * 100)
banknot = [50000, 20000, 10000, 5000, 2000, 1000, 500]
coin = [200, 100, 50, 20, 10, 5, 2, 1]
banknot_result = {}
coin_result = {}
for i in banknot:
    count = cents // i
    cents = cents % i
    if count:
        banknot_result[i] = count
for i in coin:
    count = cents // i
    cents = cents % i
    if count:
        coin_result[i] = count
print('Count banknot:', sum(banknot_result.values()))
print('Count coin:', sum(coin_result.values()))
for i, q in banknot_result.items():
    print(q, 'x', int(i / 100))
for i, q in coin_result.items():
    if i % 100 == 0:
        print(q, 'x', int(i / 100))
    else:
        print(q, 'x', i / 100)
