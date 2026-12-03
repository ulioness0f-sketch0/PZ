# Даны целые числа N (>2), A и B. Сформировать и вывести целочисленный список размера 10, первый элемент которого равен A,
# второй равен B, а каждый последующий элемент равен сумме всех предыдущих.
while True:
    try:
        N = int(input("Введите N (больше 2): "))
        A = int(input("Введите A: "))
        B = int(input("Введите B: "))

        if N <= 2:
            print("Ошибка! N должно быть больше 2")
            continue
        break
    except ValueError:
        print("Ошибка! Нужно вводить целые числа")

numbers = [A, B]

while len(numbers) < 10:
    next_number = sum(numbers)
    numbers.append(next_number)

print("Полученный список: ", numbers)