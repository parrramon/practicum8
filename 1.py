text = input("Введите текст: ")

current_count = 0
max_count = 0

for char in text:
    if char.isspace():
        current_count += 1
        if current_count > max_count:
            max_count = current_count
    else: current_count = 0

print('Максимальное количество последовательных пробелов:', max_count)