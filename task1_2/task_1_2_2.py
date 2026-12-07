def is_triangle(a: float, b: float, c: float) -> bool:
    """
    Проверяет, можно ли построить треугольник с такими сторонами.
    Условие: сумма любых двух сторон должна быть строго больше третьей.
    """
    if a <= 0 or b <= 0 or c <= 0:
        return False
    return (a + b > c) and (a + c > b) and (b + c > a)

if __name__ == "__main__":
    try:
        side1 = float(input("Введите сторону 1: "))
        side2 = float(input("Введите сторону 2: "))
        side3 = float(input("Введите сторону 3: "))
        
        if is_triangle(side1, side2, side3):
            print("Треугольник уже существует.")
        else:
            print("Треугольник с такими сторонами невозможен.")
    except ValueError:
        print("Ошибка: введите корректные числа.")