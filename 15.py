number = input('Число ')

print('\n' * 25)

for _ in range(10):
    attempt = input('Введите число: ')

    bulls = 0
    cows = 0

    for i in range(4):
        if attempt[i] == number[i]:
            bulls += 1
        elif attempt[i] in number:
            cows += 1
    print('Быков:', bulls, 'Коров:', cows)

    if bulls == 4:
        print('УРА! Победа!')
        break

else:
    print('Проигрыш :(')