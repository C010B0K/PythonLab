def is_anagram(text1: str, text2: str) -> bool:
    """
    Проверяет, является ли второй текст анаграммой первого.
    Игнорирует пробелы, регистр и знаки препинания.
    """
    # Очищаем строки: оставляем только буквы/цифры и приводим к нижнему регистру
    clean1 = "".join(c.lower() for c in text1 if c.isalnum())
    clean2 = "".join(c.lower() for c in text2 if c.isalnum())
    
    # Если длины разные, они не могут быть анаграммами
    if len(clean1) != len(clean2):
        return False
        
    # Сравниваем отсортированные наборы символов
    return sorted(clean1) == sorted(clean2)

if __name__ == "__main__":
    text1 = input("Введите первый текст: ")
    text2 = input("Введите второй текст: ")
    
    if is_anagram(text1, text2):
        print("Текст является анаграммой")
    else:
        print("Тексты не являются анаграммами.")