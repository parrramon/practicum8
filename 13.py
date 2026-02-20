count = 0
while True:
    ticket = input('Билет: ')
    count += 1
    length = len(ticket)

    if length % 2 == 0:
        mid = length // 2

        part1 = ticket[:mid]
        part2 = ticket[mid:]

        summ1 = sum(map(int, part1))
        summ2 = sum(map(int, part2))

        if summ1 == summ2:
            print(count)
            break