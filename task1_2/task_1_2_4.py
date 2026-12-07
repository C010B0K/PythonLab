import math

def solve_quadratic(a: float, b: float, c: float) -> tuple:
    """
    Находит корни квадратного уравнения ax^2 + bx + c = 0.
    Возвращает кортеж с результатами (тип, корень1, корень2).
    """
    if a == 0:
        return ("Не является квадратным уравнением (a=0)", None, None)
    
    discriminant = b**2 - 4*a*c
    
    if discriminant > 0:
        x1 = (-b + math.sqrt(discriminant)) / (2*a)
        x2 = (-b - math.sqrt(discriminant)) / (2*a)
        return ("Два разных корня", x1, x2)
    elif discriminant == 0:
        x = -b / (2*a)
        return ("Один корень (кратный)", x, None)
    else:
        return ("Нет действительных корней", None, None)

if __name__ == "__main__":
    try:
        print("Введите коэффициенты для уравнения ax^2 + bx + c = 0:")
        a = float(input("a: "))
        b = float(input("b: "))
        c = float(input("c: "))
        
        status, x1, x2 = solve_quadratic(a, b, c)
        
        print(f"\nРезультат: {status}")
        if x1 is not None:
            print(f"x1 = {x1}")
        if x2 is not None:
            print(f"x2 = {x2}")
            
    except ValueError:
        print("Ошибка: коэффициенты должны быть числами.")