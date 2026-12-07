def sort_by_area(objects: list) -> list:
    """
    Сортирует список объектов по убыванию площади.
    Формат кортежа: (название, сторона1, сторона2)
    """
    return sorted(objects, key=lambda x: x[1] * x[2], reverse=True)

if __name__ == "__main__":
    l = [
        ('Объект1', 5, 10),
        ('Объект2', 7, 10),
        ('Объект3', 3, 4)
    ]
    
    print("Исходный список:")
    for obj in l:
        print(f"  {obj}")
        
    sorted_l = sort_by_area(l)
    
    print("\nОтсортировано по убыванию площади:")
    for obj in sorted_l:
        print(f"  {obj} (Площадь: {obj[1] * obj[2]})")