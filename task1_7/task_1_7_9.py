def rnd_gen(seed):
    while True:
        seed = (seed * 73129 + 95121) % 100000
        yield seed / 100000


rnd = rnd_gen(100)

print(next(rnd))
print(next(rnd))
print(next(rnd))