def celsius_to_fahrenheit(celsius: float) -> float:
    """
    Переводит температуру из градусов Цельсия в градусы Фаренгейта.
    Формула: F = C * 9/5 + 32
    """
    return (celsius * 9 / 5) + 32

if __name__ == "__main__":
    try:
        c_temp = float(input("Введите температуру в градусах Цельсия: "))
        f_temp = celsius_to_fahrenheit(c_temp)
        print(f"{c_temp}°C = {f_temp}°F")
    except ValueError:
        print("Ошибка: пожалуйста, введите число.")