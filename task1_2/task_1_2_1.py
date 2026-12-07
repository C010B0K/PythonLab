def max_of_two(a: float, b: float) -> float:
    """Возвращает большее из двух чисел."""
    return a if a > b else b

if __name__ == "__main__":
    try:
        num1 = float(input("Введите первое число: "))
        num2 = float(input("Введите второе число: "))
        print(f"Большее число: {max_of_two(num1, num2)}")
    except ValueError:
        print("Ошибка: введите корректные числа.")