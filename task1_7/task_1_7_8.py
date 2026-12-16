def cards_gen():
    suits = ['Червы', 'Бубны', 'Крести', 'Пики']
    values = ['6', '7', '8', '9', '10', 'Валет', 'Дама', 'Король', 'Туз']

    for suit in suits:
        for value in values:
            yield value + ' ' + suit


cards = cards_gen()

for card in cards:
    print(card)