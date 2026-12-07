def main():
    """
    Управление складом по принципу LIFO (последним пришел, первым ушел).
    Формат ввода прихода: "количество стоимость"
    Формат ввода расхода: "-количество"
    """
    warehouse = []
    
    while True:
        user_input = input("> ").strip()
        if not user_input:
            break
            
        parts = user_input.split()
        
        try:
            if len(parts) == 2:
                # Приход
                qty = int(parts[0])
                cost = int(parts[1])
                if qty <= 0 or cost <= 0:
                    print("Количество и стоимость должны быть положительными.")
                    continue
                warehouse.append((qty, cost))
                
            elif len(parts) == 1:
                # Расход
                qty_to_remove = abs(int(parts[0]))
                
                while qty_to_remove > 0 and warehouse:
                    last_qty, last_cost = warehouse[-1]
                    
                    if last_qty > qty_to_remove:

                        cost_per_item = last_cost / last_qty
                        new_qty = last_qty - qty_to_remove
                        new_cost = int(new_qty * cost_per_item) # округляем
                        
                        warehouse[-1] = (new_qty, new_cost)
                        qty_to_remove = 0
                    else:

                        qty_to_remove -= last_qty
                        warehouse.pop()
            else:
                print("Неверный формат ввода.")
                continue
                
            # Подсчет остатков
            total_qty = sum(q for q, c in warehouse)
            total_cost = sum(c for q, c in warehouse)
            print(f"{total_qty} {total_cost}")
            
        except ValueError:
            print("Ошибка ввода: пожалуйста, используйте числа.")

if __name__ == "__main__":
    main()