def left_rotate(lst: list, shift: int) -> list:
    """
    Выполняет циклический сдвиг списка влево на shift элементов.
    """
    if not lst:
        return []
    
    # Защита от сдвига больше длины списка
    shift = shift % len(lst)
    
    # Срез: берем элементы с shift до конца + элементы от 0 до shift
    return lst[shift:] + lst[:shift]

if __name__ == "__main__":
    try:
        # Ввод списка строкой (например: "1 2 3 4 5"), затем разбиваем на числа
        input_str = input("Введите список чисел через пробел: ")
        numbers = [int(x) for x in input_str.split()]
        
        shift_amount = int(input("Введите число (сдвиг влево): "))
        
        result = left_rotate(numbers, shift_amount)
        print(f"Результат: {result}")
        
    except ValueError:
        print("Ошибка: введите корректные числа.")