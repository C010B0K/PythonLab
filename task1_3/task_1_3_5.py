def sum_positive(matrix: list) -> int:
    """Возвращает сумму всех положительных элементов в матрице."""
    total = 0
    for row in matrix:
        for element in row:
            if element > 0:
                total += element
    return total

if __name__ == "__main__":

    l = [
        [1, 2, 3, -1],
        [5, 4, 4, 6],
        [1, -3, 2, -3]
    ]
    result = sum_positive(l)
    print(f"Сумма положительных элементов: {result}")