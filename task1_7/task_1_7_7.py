def combine(functions):
    def result(x):
        for f in functions:
            x = f(x)
        return x

    return result


f = combine([lambda x: x ** 2, lambda x: x + 3])

print(f(2))