def change_money(amount: int) -> dict:
    """
    Разменивает сумму на монеты 10, 5, 2, 1.
    Возвращает словарь {номинал: количество}.
    """
    coins = [10, 5, 2, 1]
    result = {}
    
    for coin in coins:
        count = amount // coin
        if count > 0:
            result[coin] = count
        amount %= coin
        
    return result

if __name__ == "__main__":
    try:
        amount = int(input("Введите сумму денег (целое число): "))
        if amount < 0:
            print("Ошибка: сумма не может быть отрицательной.")
        else:
            change = change_money(amount)
            print(f"Размен суммы {amount}:")
            for coin, count in change.items():
                print(f"  Монета {coin} руб.: {count} шт.")
    except ValueError:
        print("Ошибка: введите целое число.")