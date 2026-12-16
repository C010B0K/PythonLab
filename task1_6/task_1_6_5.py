cities = {
    'Ростов': 'РФ',
    'СПб': 'РФ',
    'Москва': 'РФ',
    'Рим': 'Италия',
    'Милан': 'Италия'
}

countries = {}

for city, country in cities.items():

    if country not in countries:
        countries[country] = []

    countries[country].append(city)

print(countries)