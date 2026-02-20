sentence = input('Введите предложение: ')

words = sentence.split()

shortest_word_lenght = len(words[0])

for word in words:
    if len(word) < shortest_word_lenght:
            shortest_word_lenght = len(word)

print(shortest_word_lenght)

