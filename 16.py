text = input('Введите текст: ')
count = 0
correct = True

for char in text:
    if char == '(':
        count += 1
    elif char == ')':
        count -= 1

    if count < 0:
        correct = False
        break

if correct and count == 0:
    print('Всё верно')

else:
    print('Неверно')