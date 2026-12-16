def integrate(f, a, b):
    delta = 0.001
    s = 0

    x = a

    while x < b:
        s += f(x) * delta
        x += delta

    return s


print(integrate(lambda x: 3 * x ** 2, 1, 3))