import math

def circle_area(radius: float) -> float:
    """
    Рассчитывает площадь круга по заданному радиусу.
    Формула: S = π * r^2
    """
    if radius < 0:
        raise ValueError("Радиус не может быть отрицательным")
    
    # Используем math.pi
    return math.pi * (radius ** 2)

if __name__ == "__main__":
    try:
        r = float(input("Введите радиус круга: "))
        area = circle_area(r)
        # Округляем до 2 знаков для красивого вывода
        print(f"Площадь круга равна: {area:.2f}")
    except ValueError as e:
        print(f"Ошибка: {e}")