import hashlib

file = open('text.txt', 'w', encoding='utf-8')
file.write('Привет! Это проверка файла.')
file.close()

file = open('text.txt', 'rb')
data = file.read()
file.close()

md5 = hashlib.md5(data).hexdigest()

file = open('md5.txt', 'w')
file.write(md5)
file.close()

print('Контрольная сумма сохранена!')

file = open('text.txt', 'rb')
new_data = file.read()
file.close()

new_md5 = hashlib.md5(new_data).hexdigest()

file = open('md5.txt', 'r')
old_md5 = file.read()
file.close()

if old_md5 == new_md5:
    print('Файл не изменился')
else:
    print('Файл был изменён')