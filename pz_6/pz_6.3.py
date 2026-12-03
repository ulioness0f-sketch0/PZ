# Дан список размера N и целое число K (1 < K < N). Осуществить сдвиг элементов
# список вправо на K позиций (при этом A1 перейдет в AK+1, A2 — в AK+2, ..AN-K — в
# AN, а исходное значение K последних элементов будет потеряно). Первые K
# элементов полученного списка положить равными 0.
while True:
    try:
        N = int(input("Введите размер списка N: "))

        if N <= 2:
            print("Ошибка! N должно быть больше 2")
            continue
        break
    except ValueError:
        print("Ошибка! Нужно ввести целое число")

numbers = []
i = 0

while i < N:
    try:
        num = int(input("Введите элемент списка: "))
        numbers.append(num)
        i += 1

    except ValueError:
        print("Ошибка! Нужно ввести целое число")

while True:
    try:
        K = int(input("Введите K (1 < K < N): "))

        if K <= 1 or K >= N:
            print("Ошибка! K должно быть больше 1 и меньше N")
            continue
        break
    except ValueError:
        print("Ошибка! Нужно ввести целое число")

i = N - 1

while i >= K:
    numbers[i] = numbers[i - K]
    i -= 1

i = 0

while i < K:
    numbers[i] = 0
    i += 1
print("Полученный список: ", numbers)