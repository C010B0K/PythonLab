def tabulate(f, a, b):
    for x in range(a, b + 1):
        print(x, '-', f(x))


tabulate(lambda x: x ** 2, 3, 7)