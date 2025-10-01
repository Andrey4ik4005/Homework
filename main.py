year =  int(input("Введите год: "))
if year % 4 == 0:
    print(year, "Високосный год")
else:
    print(year, 'Обычный год')