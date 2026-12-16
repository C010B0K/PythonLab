results = {
    ('Динамо', 'Ростов'): (1, 3),
    ('Динамо', 'Спартак'): (2, 1),
    ('Ростов', 'Динамо'): (3, 3),
    ('Ростов', 'Спартак'): (0, 0),
    ('Спартак', 'Динамо'): (1, 1),
    ('Спартак', 'Ростов'): (1, 4)
}

points = {}

for match, score in results.items():
    team1 = match[0]
    team2 = match[1]

    score1 = score[0]
    score2 = score[1]

    # Добавляем команды в словарь
    if team1 not in points:
        points[team1] = 0

    if team2 not in points:
        points[team2] = 0

    # Определяем победителя
    if score1 > score2:
        points[team1] += 3

    elif score1 < score2:
        points[team2] += 3

    else:
        points[team1] += 1
        points[team2] += 1

print('Итог чемпионата:')

for team, score in points.items():
    print(team, '-', score, 'очков')