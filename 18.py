text = input("Введите текст: ")
width = int(input("Ширина колонки: "))

words = text.split()
current_line = []
current_len = 0

for word in words:

    if current_len + len(word) + len(current_line) <= width:
        current_line.append(word)
        current_len += len(word)
    else:

        if len(current_line) == 1:
            print(current_line[0])
        else:
            total_spaces = width - current_len
            gaps = len(current_line) - 1

            base_space = total_spaces // gaps
            extra_spaces = total_spaces % gaps

            line_str = ""
            for i in range(gaps):
                line_str += current_line[i]
                line_str += " " * base_space
                # Если остались лишние пробелы, добавляем по одному
                if i < extra_spaces:
                    line_str += " "

            line_str += current_line[-1]
            print(line_str)

        # Начинаем новую строку с текущего слова, которое не влезло
        current_line = [word]
        current_len = len(word)

print(" ".join(current_line))