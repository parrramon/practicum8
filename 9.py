sentence = input('Введите предложение: ')
words = sentence.split()

for word in words:
    if words.count(word) == 2:
        print('Повторяется слово: ', word)
        break