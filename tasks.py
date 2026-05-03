# squares = [i**2 for i in range(1, 6)]
#
# print(squares)

# fruits = ['apple', 'banana', 'cherry']
#
# upper_fruits = [i.upper() for i in fruits]
#
# print(upper_fruits)

# new_list = [1, 2, 4, 7]
#
# a,b,c,d = new_list
#
# print(a,b,c,d)
#
# count_students = int(input())
# information_of_students = []
#
# for _ in range(count_students):
#     name, grade = input().split()
#     grade = int(grade)
#     information_of_students.append((name, grade))
#
# top_student = information_of_students[0]
# low_student = information_of_students[0]
# total = 0
# upper_students = []
#
# for name, grade in information_of_students:
#     if grade > top_student[1]:
#         top_student = (name, grade)
#     if grade < low_student[1]:
#         low_student = (name, grade)
#     total += grade
#     upper_students.append((name.upper(), grade))
#
# average = total / len(information_of_students)
#
# print(f'Студент с самой высокой оценкой: {top_student[0]}')
# print(f'Студент с самой низкой оценкой: {low_student[0]}')
# print(f'Средняя оценка: {average:.2f}')
# print(f'Список с заглавными именами: {upper_students}')


# count_student = int(input())
#
# my_dict = {}
#
# for _ in range(count_student):
#     info = input().split()
#     name = info[0]
#     grade = int(info[1])
#     if name not in my_dict:
#         my_dict[name] = [grade]
#     else:
#         my_dict[name].append(grade)


data = [
    ('Alex', 90),
    ('Bob', 85),
    ('Alex', 80),
    ('Bob', 70),
]

my_dict = {}


for name, grade in data:
    if name not in my_dict:
        my_dict[name] = [grade]
    else:
        my_dict[name].append(grade)


print(my_dict)