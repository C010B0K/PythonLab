def diff(f):
    delta = 0.001

    def derivative(x):
        return (f(x + delta) - f(x)) / delta

    return derivative


f_shtrih = diff(lambda x: x ** 2)

print(f_shtrih(2))