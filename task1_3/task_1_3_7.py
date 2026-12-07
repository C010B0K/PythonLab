def digit_sum(number: int) -> int:
    """Находит сумму цифр целого числа (без преобразования в строку)."""
    number = abs(number) # На случай отрицательного ввода
    total = 0
    while number > 0:
        total += number % 10
        number //= 10
    return total

if __name__ == "__main__":
    try:
        num = int(input("Введите целое число: "))
        result = digit_sum(num)
        print(f"Сумма разрядов числа {num}: {result}")
    except ValueError:
        print("Ошибка: введите целое число.")