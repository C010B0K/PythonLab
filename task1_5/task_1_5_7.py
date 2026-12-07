def generate_distance_matrix(n: int) -> list:
    """
    Заполняет матрицу n x n (где n - нечетное) значениями,
    равными расстоянию от центра матрицы.
    """
    center = n // 2
    matrix = []
    for i in range(n):
        row = []
        for j in range(n):

            dist = max(abs(i - center), abs(j - center))
            row.append(dist)
        matrix.append(row)
    return matrix

if __name__ == "__main__":
    try:
        n = int(input("Введите нечетное число n (размер матрицы): "))
        if n <= 0 or n % 2 == 0:
            print("Ошибка: число должно быть положительным и нечетным.")
        else:
            matrix = generate_distance_matrix(n)
            print("\nМатрица расстояний:")
            for row in matrix:

                print(" ".join(str(x) for x in row))
    except ValueError:
        print("Ошибка: введите целое число.")