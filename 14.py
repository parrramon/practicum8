hint = input('Подсказка ')
word = input('Слово ')

print('\n' * 25)

hide_word = list('*' * len(word))
for _ in range(10):
    print(hint)
    print(hide_word)

    choice = input('Буква: 0, слово: 1')
    if choice == '0':
        letter = input('Введите букву: ')

        for i in range(len(word)):
            if word[i] == letter:
                hide_word[i] = letter

        if '*' not in hide_word:
            print('УРА! Победа!')
            break

    elif choice == '1':
        attempt = input('Введите слово: ')
        if attempt == word:
            print('УРА! Победа!')
            break
        else:
            print('Вы проиграли :(')
            break

else:
    print('Попытки кончились...')
