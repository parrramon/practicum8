def calc(expression):
    # разбиваем строку на числа и знаки
    parts = []
    num = ""
    for char in expression:
        if char in "+-*/":
            parts.append(float(num))
            parts.append(char)
            num = ""
        else:
            num += char
    parts.append(float(num))
    # умножение и деление
    i = 0
    while i < len(parts):
        if parts[i] == '*' or parts[i] == '/':
            op = parts[i]
            # Число слева от знака
            left = parts[i - 1]
            # Число справа от знака
            right = parts[i + 1]

            res = left * right if op == '*' else left / right

            # заменяем на результат
            parts[i - 1] = res
            # удаляем знак и правое число
            del parts[i:i + 2]
            i -= 1
        i += 1

    # сложение и вычитание
    result = parts[0]
    for i in range(1, len(parts), 2):
        op = parts[i]
        num = parts[i + 1]
        if op == '+':
            result += num
        else:
            result -= num

    return result

text = input("Введите выражение: ").replace(" ", "")

while '(' in text:
    end = text.find(')')

    # Ищем открывающую скобку, ближайшую СЛЕВА к найденной закрывающей
    start = text.rfind('(', 0, end)
    # берём часть внутри скобок
    inner = text[start + 1: end]

    res = calc(inner)

    text = text[:start] + str(res) + text[end + 1:]

print(calc(text))