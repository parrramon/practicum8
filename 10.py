sentence = input('Введите предложение: ')
words = sentence.split()
first_word = words[0]

for word in words[1:]:
    if word != first_word and len(set(word)) == len(word):
        print(word)
