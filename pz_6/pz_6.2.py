# Дан список размера N. Найти максимальный из его локальных минимумов (локальный минимум — это элемент,
# который меньше любого из своих соседей).
while True:
    try:
        N = int(input("Введите размер списка N: "))

        if N < 3:
            print("Ошибка! N должно быть не меньше 3")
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

local_min = []

i = 1
while i < N - 1:
    if numbers[i] < numbers[i - 1] and numbers[i] < numbers[i + 1]:
        local_min.append(numbers[i])

    i += 1

if len(local_min) > 0:
    print("Локальные минимумы: ", local_min)
    print("Максимальный локальный минимум: ", max(local_min))
else:
    print("Локальных минимумов нет")