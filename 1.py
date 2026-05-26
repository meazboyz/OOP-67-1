day = int(input("Введите день рождения: "))
month = int(input("Введите месяц рождения: "))

days_in_month = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

if month < 1 or month > 12 or day < 1 or day > days_in_month[month - 1]:
    print("Пожалуйста, введите корректную дату")
else:
    if (month == 3 and day >= 21) or (month == 4 and day <= 20):
        print("Овен")
    elif (month == 4 and day >= 21) or (month == 5 and day <= 21):
        print("Телец")
    elif (month == 5 and day >= 22) or (month == 6 and day <= 21):
        print("Близнецы")
    elif (month == 6 and day >= 22) or (month == 7 and day <= 22):
        print("Рак")
    elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
        print("Лев")
    elif (month == 8 and day >= 23) or (month == 9 and day <= 23):
        print("Дева")
    elif (month == 9 and day >= 24) or (month == 10 and day <= 23):
        print("Весы")
    elif (month == 10 and day >= 24) or (month == 11 and day <= 22):
        print("Скорпион")
    elif (month == 11 and day >= 23) or (month == 12 and day <= 22):
        print("Стрелец")
    elif (month == 12 and day >= 23) or (month == 1 and day <= 20):
        print("Козерог")
    elif (month == 1 and day >= 21) or (month == 2 and day <= 19):
        print("Водолей")
    elif (month == 2 and day >= 20) or (month == 3 and day <= 20):
        print("Рыбы")