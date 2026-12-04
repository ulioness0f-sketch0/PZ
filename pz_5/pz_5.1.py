# Составить функцию, которая выведет на экран строку, содержащую задаваемое с клавиатуры число символов.
while True:
    try:
        n = int(input("Введите количество символов: "))

        if n <= 0:
            print("Ошибка! Введите положительное число.")
            continue
        break

    except ValueError:
        print("Ошибка! Нужно ввести целое число.")

def Simvols(n):
    string = ""
    i = 0
    while i < n:
        string += "*"
        i += 1
    return string

print(Simvols(n))
