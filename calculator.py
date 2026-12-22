def calculate(a, b, operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        if b == 0:
            raise ZeroDivisionError
        return a / b
    elif operation == "**":
        return a ** b
    elif operation == "%":
        if b == 0:
            raise ZeroDivisionError
        return a % b
    else:
        raise ValueError("Неизвестная операция")

while True:
    print("\nКалькулятор")
    print("Операции: +, -, *, /, **, %")
    print("0 - Выход")

    operation = input("Выберите операцию: ")

    if operation == "0":
        break

    try:
        a = float(input("Введите первое число: "))
        b = float(input("Введите второе число: "))

        result = calculate(a, b, operation)
        print("Результат:", result)

    except ZeroDivisionError:
        print("Ошибка: деление на ноль")
    except ValueError:
        print("Ошибка: некорректные данные или операция")
    except OverflowError:
        print("Ошибка: слишком большое число")
