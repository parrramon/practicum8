text = input('Введите текст:')
for char in set(text):
    if text.count(char) == 3:
        print(char)
        break
        