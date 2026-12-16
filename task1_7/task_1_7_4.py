def compare_dicts(dict1, dict2):
    for key in dict1:
        if key not in dict2:
            print(key, '-', dict1[key], 'есть только в первом словаре')
        elif dict1[key] != dict2[key]:
            print(key, '-', dict1[key], 'и', dict2[key])

    for key in dict2:
        if key not in dict1:
            print(key, '-', dict2[key], 'есть только во втором словаре')


a = {'name': 'Вася', 'age': 20, 'city': 'Москва'}
b = {'name': 'Петя', 'age': 20, 'country': 'РФ'}

compare_dicts(a, b)