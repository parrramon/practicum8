def can_divide_word(word, pos):

    vowels = "аеёиоуыэюя"

    if len(word) < 4 or pos < 2 or pos > len(word) - 2:
        return False
    # Перенос после гласной
    if word[pos - 1].lower() in vowels:
        return True
    # Перенос между слогами
    if word[pos - 1].lower() not in vowels and word[pos].lower() in vowels:
        return True
    return False


def justify_text(text, width):
    words = text.split()
    lines = []
    current_line = []

    for word in words:
        while True:

            line_len = sum(len(w) for w in current_line) + len(current_line) - 1
            space_left = width - line_len - 1  # -1 для пробела

            if len(word) <= space_left:
                current_line.append(word)
                break
            else:
                # Пытаемся перенести часть слова
                for pos in range(min(space_left - 1, len(word) - 1), 0, -1):
                    if can_divide_word(word, pos):
                        part1 = word[:pos] + '-'
                        part2 = word[pos:]
                        current_line.append(part1)
                        lines.append(' '.join(current_line))
                        current_line = []
                        word = part2
                        break
                else:
                    # Не смогли перенести - новая строка
                    if current_line:
                        lines.append(' '.join(current_line))
                    current_line = [word]
                    break

    if current_line:
        lines.append(' '.join(current_line))

    # Выравниваем строки по ширине
    result = []
    for i, line in enumerate(lines):
        words_in_line = line.split()
        if i == len(lines) - 1 or len(words_in_line) == 1:
            result.append(line.ljust(width))
        else:
            spaces = width - sum(len(w) for w in words_in_line)
            gaps = len(words_in_line) - 1
            base, extra = divmod(spaces, gaps)
            line_parts = []
            for j in range(gaps):
                line_parts.append(words_in_line[j] + ' ' * (base + (1 if j < extra else 0)))
            line_parts.append(words_in_line[-1])
            result.append(''.join(line_parts))

    return '\n'.join(result)

text = input("Введите текст: ")
width = int(input("Введите ширину колонки: "))

print("\nРезультат:\n" + justify_text(text, width))