def copyrite(author):
    def decorator(func):
        def wrapper():
            text = func()
            return text + '\n(c) ' + author

        return wrapper

    return decorator


@copyrite('Иванов И.И.')
def some_func():
    return 'Какой-то текст'


print(some_func())