import math

circle1 = {'center': (3, 7), 'radius': 2}
circle2 = {'center': (10, 7), 'radius': 3}

x1, y1 = circle1['center']
x2, y2 = circle2['center']

r1 = circle1['radius']
r2 = circle2['radius']

distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

point1 = (
    x1 + r1 * (x2 - x1) / distance,
    y1 + r1 * (y2 - y1) / distance
)

point2 = (
    x2 - r2 * (x2 - x1) / distance,
    y2 - r2 * (y2 - y1) / distance
)

print('Первая точка:', point1)
print('Вторая точка:', point2)