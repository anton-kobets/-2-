number = int(input("Введіть тризначне ціле число: "))

if not 100 <= abs(number) <= 999:
    print("Помилка: потрібно ввести тризначне число")
else:
    sign = -1 if number < 0 else 1
    value = abs(number)

    hundreds = value // 100
    tens = value // 10 % 10
    units = value % 10

    reversed_number = sign * (units * 100 + tens * 10 + hundreds)
    print(f"Реверс числа {number}: {reversed_number}")