def find_longest_word(text: str) -> str:
    """Находит самое длинное слово в тексте."""

    words = text.split()
    if not words:
        return ""
    

    longest = max(words, key=len)
    return longest

if __name__ == "__main__":
    user_text = input("Введите текст: ")

    import string
    cleaned_text = user_text.translate(str.maketrans('', '', string.punctuation))
    
    result = find_longest_word(cleaned_text)
    if result:
        print(f"Самое длинное слово: '{result}' (длина: {len(result)})")
    else:
        print("Текст пуст или не содержит слов.")