print("Калькулятор")

a = float(input("Введите первое число: "))
b = float(input("Введите второе число: "))

print("1 - Сложение")
print("2 - Вычитание")
print("3 - Умножение")
print("4 - Деление")

operation = input("Выберите операцию: ")

if operation == "1":
    print("Результат:", a + b)
elif operation == "2":
    print("Результат:", a - b)
elif operation == "3":
    print("Результат:", a * b)
elif operation == "4":
    print("Результат:", a / b)
else:
    print("Неверная операция")
