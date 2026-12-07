def print_stairs(text: str):
    """Выводит каждый символ строки с новой строки."""
    for char in text:
        print(char)

if __name__ == "__main__":
    user_text = input("Введите строку: ")
    print_stairs(user_text)