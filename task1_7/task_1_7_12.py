def copyrite(*authors, **info):
    def decorator(func):
        def wrapper():
            text = func()

            for author in authors:
                text += '\n(c) ' + author

            for key, value in info.items():
                text += '\n' + key + ' - ' + str(value)

            return text

        return wrapper

    return decorator


@copyrite('Иванов И.И.', 'Петров П.П.', year=2022)
def some_func():
    return 'Какой-то текст'


print(some_func())