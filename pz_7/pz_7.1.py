# Дан символ C, изображающий цифру или букву (латинскую или русскую). Если C изображает цифру,
# то вывести строку «digit», если латинскую букву — вывести строку «lat», если русскую — вывести строку «rus
while True:
    try:
        C = input("Введите один символ: ")

        if len(C) != 1:
            print("Ошибка! Нужно ввести только один символ.")
            continue

        if C.isdigit():
            print("digit")

        elif C.isascii() and C.isalpha():
            print("lat")

        elif C.isalpha():
            print("rus")

        else:
            print("Ошибка! Введите цифру или букву.")
        break
    except ValueError:
        print("Ошибка ввода!")