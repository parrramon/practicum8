sentence = input('Введите предложение: ')

words = sentence.split()
reversed_words = words[::-1]
print(*reversed_words)
