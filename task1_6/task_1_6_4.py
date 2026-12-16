countries = {
    'РФ': ['Ростов', 'Москва', 'СПб'],
    'Италия': ['Рим', 'Милан']
}

cities = {}

for country, towns in countries.items():
    for town in towns:
        cities[town] = country

print(cities)