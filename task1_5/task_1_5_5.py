def transpose_matrix(matrix: list) -> list:
    """
    Транспонирует матрицу (строки становятся столбцами).
    """
    if not matrix:
        return []
        
    return [list(row) for row in zip(*matrix)]

if __name__ == "__main__":
    original = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    
    print("Исходная матрица:")
    for row in original:
        print(row)
        
    transposed = transpose_matrix(original)
    
    print("\nТранспонированная матрица:")
    for row in transposed:
        print(row)