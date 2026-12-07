bits = input("Введіть 4-бітне двійкове число: ")

if len(bits) != 4 or any(bit not in "01" for bit in bits):
    print("Помилка: потрібно ввести рівно 4 цифри 0 або 1")
else:
    result = 0
    for bit in bits:
        result = result * 2 + int(bit)
    print(f"{bits} (2) = {result} (10)")