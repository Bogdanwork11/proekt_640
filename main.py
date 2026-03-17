def funk640BOGDAN(x):
    a1 = 3 * x**2 + 5 * x + 6
    print(f"Ответ: {a1}")

def funk320FIO(x, y):
    """
    Функция возвращает сумму двух чисел
    """
    return x + y


if __name__ == "__main__":
    choice = input("1 - вычислить выражение, 2 - сложение: ")

    if choice == "1":
        x = int(input("Введите x: "))
        funk640BOGDAN(x)

    elif choice == "2":
        x = int(input("Введите первое число: "))
        y = int(input("Введите второе число: "))
        print("Сумма:", funk320FIO(x, y))