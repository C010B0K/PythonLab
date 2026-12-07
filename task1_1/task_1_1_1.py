def is_lucky_ticket(ticket_number: str) -> bool:
    """
    Проверяет, является ли шестизначный номер билета «счастливым».
    Счастливый билет: сумма первых трех цифр равна сумме последних трех.
    """
    # Проверка, что введено ровно 6 символов и все они — цифры
    if len(ticket_number) != 6 or not ticket_number.isdigit():
        raise ValueError("Номер билета должен состоять из 6 цифр")

    first_half = sum(int(digit) for digit in ticket_number[:3])
    second_half = sum(int(digit) for digit in ticket_number[3:])
    
    return first_half == second_half

if __name__ == "__main__":
    ticket = input("Введите шестизначный номер билета: ")
    try:
        if is_lucky_ticket(ticket):
            print("Билет счастливый")
        else:
            print("Билет обычный")
    except ValueError as e:
        print(f"Ошибка: {e}")