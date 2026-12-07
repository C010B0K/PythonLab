def print_pyramid(n: int):
    """
    Строит пирамиду из единиц высотой n.
    """
    for i in range(1, n + 1):
        # Количество единиц на текущем уровне: 2 * i - 1
        ones_count = 2 * i - 1
        # Количество пробелов слева для центрирования: n - i
        spaces_count = n - i
        
        line = " " * spaces_count + "1" * ones_count
        print(line)

if __name__ == "__main__":
    try:
        n = int(input("Введите высоту пирамиды n: "))
        if n <= 0:
            print("Высота должна быть больше нуля.")
        else:
            print_pyramid(n)
    except ValueError:
        print("Ошибка: введите целое число.")