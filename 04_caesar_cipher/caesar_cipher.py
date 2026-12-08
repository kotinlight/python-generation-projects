#  БЛОК ФУНКЦИЙ
#  Функция проверки ввода языка
def is_valid_lang():
    while True:
        lang = input('Выберите язык текста, введя РУ или EN: ').lower().strip()
        if lang in ['ру', 'en']:
            return lang
        else:
            print('Некорректный ввод')
#  Функция проверки ввода значения сдвига
def is_valid_n(lang):
    while True:
        if lang == 'ру':
            shift = input('Введите цифровое значение сдвига от 1 до 31: ').strip()
            if shift.isdigit() and 1 <= int(shift) <= 31:
                return int(shift)
            else:
                print('Некорректный ввод')
        else:
            shift = input('Введите цифровое значение сдвига от 1 до 25: ').strip()
            if shift.isdigit() and 1 <= int(shift) <= 25:
                return int(shift)
            else:
                print('Некорректный ввод')
#  Функция шифрования в зависимости от выбранного языка
def check_left_right_limit(lang, letter, shift, direct):
    if lang == 'en':
        alphabet_len = 26
        if letter.isupper():
            left = 65
            right = 90
        else:
            left = 97
            right = 122
    else:
        alphabet_len = 32
        if letter.isupper():
            left = 1040
            right = 1071
        else:
            left = 1072
            right = 1103
    new_letter = chr(ord(letter) + shift * direct)
    if ord(new_letter) < left or ord(new_letter) > right:
        return chr(ord(new_letter) + alphabet_len * -direct)
    return new_letter
#  Функция проверки ввода направления сдвига при шифровании и дешифровании    
def ask_left_right():
    while True:
        correct_input = input('Выберите направление сдвига, введя Влево или Вправо: ').lower().strip()
        if correct_input in ['влево', 'вправо']:
            break
        else:
            print('Некорректный ввод, введите Влево или Вправо')
    return correct_input
#  Функция проверки ввода выбора режима Шифрование или Дешифрования
def ask_mode():
    while True:
        correct_input = input('Выберите режим Шифр - Шифрование, Дешифр - Дешифрование: ').lower().strip()
        if correct_input in ['шифр', 'дешифр', 'encrip', 'decrip']:
            break
        else:
            print('Некорректный ввод, введите Шифр или Дешифр')
    return correct_input
#  Функция проверки ввода повторного запуска цикла Шифрования / Дешифрования
def ask_yes_no(prompt):
    while True:
        correct_input = input(f'{prompt}: ').lower().strip()
        if correct_input in ['да', 'нет', 'yes', 'no']:
            break
        else:
            print('Некорректный ввод, введите Да или Нет')
    return correct_input
    
print('Вас приветствует программа Шифрования / Дешифрования текста - Шифр Цезаря!')
print()

#  Основная программа
texts_language = is_valid_lang() #  Выбор языка через вызов функции
direction = ask_left_right() #  Выбора направления сдвига
direct_plus_minus = 1 if direction in ['вправо'] else -1 #  Просто коэффициент для изменения знака(+/-) там где нужно, например в функции check_left_right_limit
#  Цикл шифрования
if ask_mode() in ['шифр', 'encrip']:
    while True:
        shift_to = is_valid_n(texts_language) #  Ввод значения сдвига
        text = input('Введите текст для Шифрования: ')
        text_new = ''
        for let in text:            
            if not let.isalpha():
                text_new += let
            else:
                text_new += check_left_right_limit(texts_language, let, shift_to, direct_plus_minus)
        print(text_new)
        #  Повторный запуск цикла / выход из цикла
        repet_prompt = 'Повторить Шифрование?'
        if ask_yes_no(repet_prompt) in ['нет', 'no']:
            break
#  Цикл дешифрования
else:
    while True:
        text = input('Введите текст для Дешифрования: ')    
        if texts_language == 'ру':
            q_iteration = 31 #  Значение кол-ва итераций цикла в зависимости от языка
        else:
            q_iteration = 25
        for i in range(q_iteration):
            text_new = ''
            for let in text:
                shift_to = i + 1
                if not let.isalpha():
                    text_new += let
                else:
                    text_new += check_left_right_limit(texts_language, let, shift_to, direct_plus_minus)
            print(f'Сдвиг {i + 1} символов {direction}: {text_new}')
        print()
        #  Повторный запуск цикла / выход из цикла
        repet_prompt = 'Повторить Дешифрование?'
        if ask_yes_no(repet_prompt) in ['нет', 'no']:
            break
print()                
print('Программа окончена!')