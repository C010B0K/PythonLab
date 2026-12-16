persons = [
    {'name': 'Вася', 'age': 20},
    {'name': 'Петя', 'age': 21},
    {'name': 'Коля', 'age': 20},
    {'name': 'Лена', 'age': 19},
    {'name': 'Игорь', 'age': 40}
]

oldest = persons[0]

for person in persons:

    if person['age'] > oldest['age']:
        oldest = person

print('Самый старший:', oldest['name'])
print('Возраст:', oldest['age'])