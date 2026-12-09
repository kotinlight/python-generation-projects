UPPERCASE_LETTERS_AND_DIGITS = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
# Основная функция конвертации
def convert_to_n(number, n):
    number_n = []
    if number < 0:  # Если число отрицательное запоминаем знак
        sign = '-'
        number = abs(number)  # Берем число по модулю
    else:
        sign = ''
    if number == 0:
        return '0'
    while number > 0:
        number_n.append(UPPERCASE_LETTERS_AND_DIGITS[number % n])
        number //= n
    number_n.reverse()
    return sign + ''.join(number_n)  # Возвращаем новое число со знаком

# Функция ввода и проверки Да / Нет
def ask_yes_no(prompt):
    while True:
        correct_input = input(f'{prompt}: ').lower().strip()
        if correct_input in ['да', 'нет']:
            break
        else:
            print('Некорректный ввод, введите Да или Нет')
    return correct_input
# Функци ввода и проверки числа нового основания
def is_valid_base(prompt):
    while True:
        n = input(f'{prompt}: ').strip()
        if n.isdigit() and (1 < int(n) <= 36):
            return int(n)
        else:
            print('Основание должно быть в диапазоне от 2 до 36 включительно')
# Функция ввода и проверки числа            
def is_valid_num(prompt):
    while True:
        num = input(f'{prompt}: ').strip()
        if num.startswith('-'): #  Если число отрицательное
            sign = '-'
            num = num[1:]
        else:
            sign = ''
        if num.isdigit():
            return int(sign + num)
        else:
            print('Некорректный ввод')

while True:
    base_prompt = 'Введите основание новой системы счисления'
    base = is_valid_base(base_prompt)
    num_prompt = 'Введите число в 10-ричном счислении'
    num = is_valid_num(num_prompt)
    num_base = convert_to_n(num, base)

    print(f'Число в {base}-ричной системе счисления равно: {num_base}')

    repet_prompt = 'Повторить Конвертацию?'
    if ask_yes_no(repet_prompt) == 'нет':
        print('Выход из программы')
        break