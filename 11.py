cities = input('Введите строку городов: ').split()
players = ['Петя', 'Вася']

for i in range(1, len(cities)):
    previous_city = cities[i - 1].lower()
    current_city = cities[i].lower()

    target_char = previous_city[-2] if previous_city[-1] in 'ьъы' \
                                    else previous_city[-1]

    if current_city[0] != target_char:
        print(players[(i - 1) % 2])
        break
else:
    print(players[(len(cities) - 1) % 2])

