def is_palindrome(text: str) -> bool:
    """
    Проверяет, является ли текст палиндромом.
    Игнорирует регистр, пробелы и знаки препинания.
    """
    # Оставляем только буквы и цифры, приводим к нижнему регистру
    cleaned_text = ''.join(char.lower() for char in text if char.isalnum())
    # Сравниваем строку с ее перевернутой версией
    return cleaned_text == cleaned_text[::-1]

if __name__ == "__main__":
    user_text = input("Введите текст для проверки на палиндром: ")
    if is_palindrome(user_text):
        print("True")
    else:
        print("False")