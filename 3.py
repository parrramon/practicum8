text = input('Введите текст:')

different_letters = ''

for char in text:
    if char.isalpha():
        char = char.lower()
        if char not in different_letters:
            different_letters += char

print('В тексте', len(different_letters), 'различных букв')