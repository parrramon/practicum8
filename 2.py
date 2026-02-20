text = input('Введите текст:')

current_count = 1
max_count = 1

for symbol in range(1, len(text)):
    if text[symbol] == text[symbol - 1]:
        current_count += 1
        if current_count > max_count:
            max_count = current_count
    else:
        current_count = 1

print('Максимально число идущих подряд символов:', max_count)
