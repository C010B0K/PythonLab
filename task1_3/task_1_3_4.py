import math

def route_length(route: list) -> float:
    """Вычисляет длину маршрута по списку координат точек."""
    total_length = 0.0
    for i in range(len(route) - 1):
        x1, y1 = route[i]
        x2, y2 = route[i + 1]
        distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
        total_length += distance
    return total_length

if __name__ == "__main__":
    route = [(1, 0), (2, 5), (4, 7), (3, 9)]
    length = route_length(route)
    print(f"Длина маршрута: {length:.2f}")