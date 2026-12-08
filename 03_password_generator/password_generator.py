import random

print('','Вас приветствует программа генерации безопасных паролей!', '_' * 90, '', sep='\n')

#  Константы
DIGITS = '0123456789'
LOWERCASE_LETTERS = 'abcdefghijklmnopqrstuvwxyz'
UPPERCASE_LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
PUNCTUATION = '!#$%&*+-=?@^_'
AMBIGUOUS = 'il1Lo0O'

#  БЛОК ФУНКЦИЙ
#  Функция ввода количества паролей и его проверки
def is_valid_quantity_pass(prompt):
    while True: 
        correct_input = input(f'{prompt}: ').strip()
        if correct_input.isdigit() and int(correct_input) > 0:
            break
        else:
            print('Некорректный ввод')    
    return correct_input
#  Функция ввода длины пароля и его проверки
def is_valid_len_pass(prompt):
    while True: 
        correct_input = input(f'{prompt}: ').strip()
        if correct_input.isdigit() and int(correct_input) > 8:
            break
        else:
            print('Некорректный ввод')    
    return correct_input
#  Функция ввода Да / Нет и его проверки
def ask_yes_no(prompt):
    while True:
        correct_input = input(f'{prompt}: ').lower().strip()
        if correct_input in ['да', 'нет']:
            break
        else:
            print('Некорректный ввод, введите Да или Нет')
    return correct_input
#  Функция проверки строки символов на пустоту
def is_valid_chars(ch):
    return ch != ''
#  Функция генерации случайного пароля
def generate_password(ch, length):
    simbols = ''
    for _ in range(length):
        simbols += random.choice(ch)
    return simbols
#  Функция генерации упорядоченного пароля
def generate_ordered_password(length, punct, uplett, digit, lowlett):
    simbols = ''
    for i in range(length):            
        if i == 0 or i == length - 1:
            simbols += random.choice(punct)
        elif i == 1 or i == length // 2 - 1 or i == length - 4:
            simbols += random.choice(uplett)
        elif i == length - 2 or i == length - 3:
            simbols += random.choice(digit)
        else:
            simbols += random.choice(lowlett)
    return simbols

#  ОСНОВНАЯ ПРОГРАММА 
#  Цикл повторного запуска
while True:
    quantity_pass_prompt = 'Введите количество паролей ЦИФРАМИ для генерации (кол-во > 0)' #  Текст подсказки для ввода
    quantity_pass = int(is_valid_quantity_pass(quantity_pass_prompt)) #  Ввод кол-ва паролей через вызов функции проверки кол-ва паролей
    len_pass_prompt = 'Укажите длину пароля ЦИФРАМИ больше 8 символов' #  Текст подсказки для ввода  
    len_pass = int(is_valid_len_pass(len_pass_prompt)) #  Ввод длины пароля через вызов функции проверки длины пароля

#  Описание упорядоченного пароля        
    print(
        '_' * 40,
        '',
        'Хотите ли Вы упорядоченный пароль?',
        'Да:',
        '1-й и последний символ - Специальный',
        '2-й с начала, в середине и 4-й символ с конца - Заглавная буква',
        'Остальные символы - строчные буквы',
        '3-й и 2-й символ с конца - Цифра',
        'Нет:',
        'Случайный пароль согласно настройкам',
        '_' * 40,
        '',
        sep = '\n'
    )
    ordered_password_prompt = 'Введите Да или Нет' #  Текст подсказки для ввода
    ordered_password = ask_yes_no(ordered_password_prompt) #  Ввод согласия / не согласия на упорядоченный пароль через вызов функции проверки ввода Да / Нет

    chars = ''

    if ordered_password == 'нет':
        while True: #  Цикл настройки строки символов
            is_digit_in_prompt = 'Включать ли цифры 0-9 (Да/Нет)' #  Текст подсказки для ввода
            is_digit_in = ask_yes_no(is_digit_in_prompt) #  Ввод включения / невключения цифр через вызов функции проверки Да / Нет
            is_upletters_in_prompt = 'Включать ли прописные буквы A-Z (Да/Нет)' #  Текст подсказки для ввода
            is_upletters_in = ask_yes_no(is_upletters_in_prompt) #  Ввод включения / невключения Заглавных букв через вызов функции проверки Да / Нет
            is_lowletters_in_prompt = 'Включать ли строчные буквы a-z (Да/Нет)' #  Текст подсказки для ввода
            is_lowletters_in = ask_yes_no(is_lowletters_in_prompt) #  Ввод включения / невключения Строчных букв через вызов функции проверки Да / Нет
            is_punct_in_prompt = 'Включать ли символы !#$%&*+-=?@^_ (Да/Нет)' #  Текст подсказки для ввода
            is_punct_in = ask_yes_no(is_punct_in_prompt) #  Ввод включения / невключения Специальных символов через вызов функции проверки Да / Нет
            is_simbols_in_prompt = 'Исключать ли неоднозначные символы il1Lo0O (Да/Нет)' #  Текст подсказки для ввода
            is_simbols_in = ask_yes_no(is_simbols_in_prompt) #  Ввод включения / невключения Неоднозначных символов через вызов функции проверки Да / Нет
    
            #  Сборка строки символов
            if is_digit_in == 'да':
                chars += DIGITS
            if is_upletters_in == 'да':
                chars += UPPERCASE_LETTERS
            if is_lowletters_in == 'да':
                chars += LOWERCASE_LETTERS
            if is_punct_in == 'да':
                chars += PUNCTUATION
            if is_simbols_in == 'да':
                for c in AMBIGUOUS:
                    chars = chars.replace(c, '')
                    
            #  Проверка строки символов на пустоту    
            if is_valid_chars(chars):
                break #  Выход из цикла настройки строки символов
            else:
                print('Необходимо выбрать хотя бы один набор символов')
    
    #  Генерация пароля        
    print('', 'Сгенерированные пароли:', '', sep='\n')    
    for i in range(quantity_pass):
        if ordered_password == 'нет':
            password = generate_password(chars, len_pass) #  Генерация случайного пароля
        else:
            password = generate_ordered_password(len_pass, PUNCTUATION, UPPERCASE_LETTERS, DIGITS, LOWERCASE_LETTERS) #  Генерация упорядоченного пароля
        print(f'{i + 1}-пароль: {password}')
    
    #  Запрос на повторный запуск цикла основной программы    
    print()
    generate_again_prompt = 'Сгенерировать еще? (Да/Нет)' #  Текст подсказки для ввода
    generate_again = ask_yes_no(generate_again_prompt) #  Ввод согласия / не согласия на повторный запуск
    if generate_again == 'нет':
        break  #  Выход из цикла повторного запуска
    
print('', 'Возвращайтесь за паролями снова. Удачи!', sep='\n')