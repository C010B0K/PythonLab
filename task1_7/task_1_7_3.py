def print_all(**kwargs):
    for key, value in kwargs.items():
        print(key, '-', value)


print_all(a=5, b=7)