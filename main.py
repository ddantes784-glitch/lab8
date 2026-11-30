from geometry import circle_area, rectangle_area, triangle_area
from power_utils import power
while True:
    print("\nВыбери действие:")
    print("1. Площадь круга")
    print("2. Площадь прямоугольника")
    print("3. Площадь треугольника")
    print("4. Возведение в степень")
    print("5. Выход")

    choice = input("Твой выбор: ")

    if choice == "1":
        r = float(input("Радиус круга: "))
        print("Площадь:", circle_area(r))

    elif choice == "2":
        a = float(input("Длина: "))
        b = float(input("Ширина: "))
        print("Площадь:", rectangle_area(a, b))

    elif choice == "3":
        base = float(input("Основание: "))
        height = float(input("Высота: "))
        print("Площадь:", triangle_area(base, height))

    elif choice == "4":
        base = float(input("Основание: "))
        exp = int(input("Степень: "))
        print("Результат:", power(base, exp))

    elif choice == "5":
        print("Выход из программы")
        break

    else:
        print("Неверный выбор!")