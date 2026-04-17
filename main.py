line = input("Введите строку: ")
result = ''                                   #собираю все буквенно-цифренные)) символы в строку
                                              # + пробелы - чтобы потом суметь поделить
for char in line:                             #Здесь решил сразу отчистить от знаков препинания,
    if char.isalnum() or char.isspace():      # чтоюы два раза не не делить сплитом
        result += char

finaly_list = result.split(' ')
quantity_words = len(finaly_list)
summ_words = 0                               #объявил переменную суммы каждого слова

for i in range(len(finaly_list)):            #считаю сумму и накапливаю в переменную summ_words
    summ_words += len(finaly_list[i])

print(f'Количество слов: {quantity_words}')
print(f'Средняя длина слова: {summ_words / quantity_words}')