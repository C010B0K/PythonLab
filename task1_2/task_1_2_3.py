def check_even_odd(number: int) -> str:
    """Проверяет число на четность."""
    if number % 2 == 0:
        return "Четное"
    else:
        return "Нечетное"

if __name__ == "__main__":
    try:
        num = int(input("Введите целое число: "))
        result = check_even_odd(num)
        print(f"Число {num}: {result}")
    except ValueError:
        print("Ошибка: пожалуйста, введите целое число.")