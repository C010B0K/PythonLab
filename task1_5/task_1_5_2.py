def identity_matrix(n: int) -> list:
    """
    Создает единичную матрицу размера n x n.
    """
    # Внутри списочного выражения проверяем, совпадает ли индекс строки и столбца
    return [[1 if row == col else 0 for col in range(n)] for row in range(n)]

if __name__ == "__main__":
    try:
        n = int(input("Введите размер матрицы n: "))
        if n <= 0:
            print("Размер должен быть больше нуля.")
        else:
            matrix = identity_matrix(n)
            for row in matrix:
                print(" ".join(str(x) for x in row))
    except ValueError:
        print("Ошибка: введите целое число.")