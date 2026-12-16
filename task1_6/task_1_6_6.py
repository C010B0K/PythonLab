text = input('Введите текст: ')

words = text.lower().split()

frequency = {}

for word in words:

    if word not in frequency:
        frequency[word] = 1
    else:
        frequency[word] += 1

print(frequency)