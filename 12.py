import keyword

name = input('Введите имя: ')

# первое проверяет нет ли спецсимволов и пробелов
# второе не даёт писать по-русски

if name.isidentifier() \
   and name.isascii() \
   and not keyword.iskeyword(name):
       print('Можно взять')

else:
       print('Нельзя')