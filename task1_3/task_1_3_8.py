def factorial(n: int) -> int:
    """Вычисляет факториал числа n (n!)."""
    if n < 0:
        raise ValueError("Факториал не определен для отрицательных чисел")
    
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

if __name__ == "__main__":
    try:
        num = int(input("Введите число для вычисления факториала: "))
        result = factorial(num)
        print(f"{num}! = {result}")
    except ValueError as e:
        print(f"Ошибка: {e}")