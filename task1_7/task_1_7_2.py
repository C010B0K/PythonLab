l = [1, 2, [3, 4, [5, 6], 7], 8, [9, 10]]


def print_list(lst):
    for x in lst:
        if type(x) == list:
            print_list(x)
        else:
            print(x)


print_list(l)