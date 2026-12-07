def generate_chessboard(n: int) -> list:
    """
    Генерирует шахматную доску n x n.
    [0][0] — белый ('w'), остальные в шахматном порядке ('b').
    """
    board = []
    for i in range(n):
        row = []
        for j in range(n):
            # Если сумма индексов четная, цвет белый, иначе черный
            if (i + j) % 2 == 0:
                row.append('w')
            else:
                row.append('b')
        board.append(row)
    return board

if __name__ == "__main__":
    try:
        n = int(input("Введите размер доски n: "))
        if n <= 0:
            print("Размер должен быть больше нуля.")
        else:
            board = generate_chessboard(n)
            for row in board:
                print(" ".join(row))
    except ValueError:
        print("Ошибка: введите целое число.")