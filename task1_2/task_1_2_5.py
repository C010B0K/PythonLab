def are_segments_intersecting(start1: float, end1: float, start2: float, end2: float) -> bool:
    """
    Проверяет, пересекаются ли два отрезка на числовой прямой.
    Касание (когда конец одного равен началу другого) считается пересечением.
    """
    # На всякий случай упорядочиваем начала и концы (если пользователь перепутал)
    s1, e1 = min(start1, end1), max(start1, end1)
    s2, e2 = min(start2, end2), max(start2, end2)
    
    # Отрезки пересекаются, если начало одного не больше конца другого, и наоборот
    return max(s1, s2) <= min(e1, e2)

if __name__ == "__main__":
    try:
        print("Введите данные для двух отрезков на числовой прямой.")
        start_1 = float(input("Введите начало первого отрезка: "))
        end_1 = float(input("Введите конец первого отрезка: "))
        start_2 = float(input("Введите начало второго отрезка: "))
        end_2 = float(input("Введите конец второго отрезка: "))
        
        if are_segments_intersecting(start_1, end_1, start_2, end_2):
            print("Отрезки пересекаются.")
        else:
            print("Отрезки НЕ пересекаются.")
            
    except ValueError:
        print("Ошибка: введите корректные числа.")