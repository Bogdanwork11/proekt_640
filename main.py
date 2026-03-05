from funcKosyanenko import funk640BOGDAN
from funk320QJK import funk320QJK

x = int(input("Enter your x"))
funk640BOGDAN(x)

# Запуск кода Джохонгира
user_input = input("Введите числа через пробел: ")
nums = [int(x) for x in user_input.split()]
result = funk320QJK(nums)
if result is None:
    print("Второго по величине элемента нет")
else:
    print("Второй по величине элемент:", result)