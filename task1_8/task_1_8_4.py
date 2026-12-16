import json

student = {
    'name': 'Иванов И.И.',
    'age': 25,
    'hobby': ['футбол', 'вышивание']
}

file = open('student.json', 'w', encoding='utf-8')
json.dump(student, file, ensure_ascii=False, indent=4)
file.close()

student['age'] = 26
student['hobby'].append('чтение')

file = open('student.json', 'w', encoding='utf-8')
json.dump(student, file, ensure_ascii=False, indent=4)
file.close()

file = open('student.json', 'r', encoding='utf-8')
student = json.load(file)
file.close()

print(student)