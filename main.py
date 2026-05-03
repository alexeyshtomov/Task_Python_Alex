# line = input("Введите строку: ")
# result = ''                                   #собираю все буквенно-цифренные)) символы в строку
#                                               # + пробелы - чтобы потом суметь поделить
# for char in line:                             #Здесь решил сразу отчистить от знаков препинания,
#     if char.isalnum() or char.isspace():      # чтоюы два раза не не делить сплитом
#         result += char
#
# finaly_list = result.split(' ')
# quantity_words = len(finaly_list)
# summ_words = 0                               #объявил переменную суммы каждого слова
#
# for i in range(len(finaly_list)):            #считаю сумму и накапливаю в переменную summ_words
#     summ_words += len(finaly_list[i])
#
# print(f'Количество слов: {quantity_words}')
# print(f'Средняя длина слова: {summ_words / quantity_words}')


students = [
    {"name": "Иван", "age": 20, "grades": {"математика": 4, "физика": 5, "химия": 3}},
    {"name": "Мария", "age": 19, "grades": {"математика": 5, "физика": 5, "химия": 5}},
    {"name": "Пётр", "age": 21, "grades": {"математика": 3, "физика": 4, "химия": 2}},
    {"name": "Анна", "age": 22, "grades": {"математика": 5, "физика": 4, "химия": 4}},
]

min_age = students[0]["age"]
youngest_name = students[0]["name"]
result = []

max_avg = sum(students[0]['grades'].values()) / len(students[0]['grades'].values())
name_student = students[0]['name']

subjects = {}

for s in students:
    if s["age"] < min_age:
        min_age = s["age"]
        youngest_name = s["name"]
    grades = s['grades'].values()
    average = sum(grades) / len(grades)
    if average > max_avg:
        max_avg = average
        name_student = s['name']
    if average > 3:
        result.append((s['name'], average))
    for subject, grades1 in s['grades'].items():
        if subject not in subjects:
            subjects[subject] = [grades1]
        else:
            subjects[subject].append(grades1)

first_subject = next(iter(subjects))
avg_subject_max = sum(subjects[first_subject]) / len(subjects[first_subject])
avg_subject_name = first_subject

for subject, grades1 in subjects.items():
    avg_subject = sum(grades1) / len(grades1)
    if avg_subject > avg_subject_max:
        avg_subject_max = avg_subject
        avg_subject_name = subject


print(f'Самый младший студент: {youngest_name}, возраст: {min_age}')
print(f'Студент с самой высокой средней оценкой: {name_student}, средний балл: {max_avg:.02f}')
print(f'Предмет с самым высоким средним баллом: {avg_subject_name}, средний балл: {avg_subject_max:.02f}')
print('Студенты с баллом выше 3.0:')
for name, res in result:
    print(f'{name}: средний балл = {res:.2f}')