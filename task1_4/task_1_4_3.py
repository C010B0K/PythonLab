def remove_duplicates(lst: list) -> list:
    """
    Удаляет дубликаты из списка, сохраняя исходный порядок элементов.
    """
    return list(dict.fromkeys(lst))

if __name__ == "__main__":
    l = [1, 2, 2, 5, 5, 7]
    print(f"Исходный список: {l}")
    
    result = remove_duplicates(l)
    print(f"Список без дубликатов: {result}")