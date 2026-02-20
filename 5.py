row1 = set(input('строка 1: '))
row2 = set(input('строка 2: '))
row3 = set(input('строка 3: '))

unique_chars_row1 = row1 - row2 - row3
unique_chars_row2 = row2 - row1 - row3
unique_chars_row3 = row3 - row1 - row2

result = unique_chars_row1 | unique_chars_row2 | unique_chars_row3

print('Символы, встречающиеся только в одной строке:', *result)
