def capitalize_text(text: str) -> str:
    """
    Делает первую букву каждого слова заглавной, а остальные — строчными.
    """
    return text.title()

if __name__ == "__main__":
    user_text = input("Введите текст: ")
    result = capitalize_text(user_text)
    print(f"Результат: {result}")