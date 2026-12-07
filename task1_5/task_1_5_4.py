def get_top_three(votes: list) -> list:
    """
    Возвращает трех победителей (сортировка по убыванию голосов).
    """
    sorted_votes = sorted(votes, key=lambda x: x[1], reverse=True)
    return sorted_votes[:3]

if __name__ == "__main__":
    votes = [
        ('31 - ая весна', 100),
        ('Цунами', 28),
        ('Привет, ромашки', 79),
        ('Лондон', 121),
        ('Осень', 79)
    ]
    
    top_3 = get_top_three(votes)
    
    print("Три победителя:")
    for i, (song, count) in enumerate(top_3, start=1):
        print(f"  {i} место: {song} ({count} голосов)")