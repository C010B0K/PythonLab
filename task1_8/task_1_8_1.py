file = open('text.txt', 'w', encoding='utf-8')
file.write('Привет! Это мой первый файл.')
file.close()

file = open('text.txt', 'r', encoding='utf-8')
text = file.read()
file.close()

print(text)