file = open('text.txt', 'w', encoding='utf-8')
file.write('Привет, мир!')
file.close()

key = 5

# Читаем файл
file = open('text.txt', 'rb')
data = file.read()
file.close()

encrypted = bytearray()

for byte in data:
    encrypted.append(byte ^ key)

file = open('encrypted.txt', 'wb')
file.write(encrypted)
file.close()

print('Файл зашифрован!')