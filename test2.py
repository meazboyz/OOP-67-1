ru_en = {
    'й': 'q', 'ц': 'w', 'у': 'e', 'к': 'r', 'е': 't',
    'н': 'y', 'г': 'u', 'ш': 'i', 'щ': 'o', 'з': 'p',
    'ф': 'a', 'ы': 's', 'в': 'd', 'а': 'f', 'п': 'g',
    'р': 'h', 'о': 'j', 'л': 'k', 'д': 'l',
    'я': 'z', 'ч': 'x', 'с': 'c', 'м': 'v', 'и': 'b',
    'т': 'n', 'ь': 'm'
}

while True:
    slovo = input("введите слово: (для выхода нажмите 'q') ")

    if slovo == 'q':
        print("программа завершена")
        break

    slovo = slovo.lower()
    new_slovo = ''

    for bukva in slovo:
        if bukva in ru_en:
            new_slovo = new_slovo + ru_en[bukva]
        else:
            new_slovo = new_slovo + bukva

    print(new_slovo)