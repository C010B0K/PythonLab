def remove_vowels(text: str) -> str:
    """
    Удаляет все гласные буквы (русские и английские) из текста.
    """
    vowels = "аеёиоуыэюяАЕЁИОУЫЭЮЯaeiouyAEIOUY"
    # Используем генератор списка для фильтрации
    return "".join(char for char in text if char not in vowels)

if __name__ == "__main__":
    user_text = input("Введите текст: ")
    result = remove_vowels(user_text)
    print(f"Результат: {result}")