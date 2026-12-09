UPPERCASE_LETTERS_AND_DIGITS = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
# Функция конвертации в 10-чную систему
def to_decimal(digits, base):
    if digits.startswith('-'):
        sign = -1
        digits = digits[1:]
    else:
        sign = 1
    num_new = 0
    for el in digits:
        digit = UPPERCASE_LETTERS_AND_DIGITS.index(el)
        num_new = num_new * base + digit
    return sign * num_new
# Функция конвертации из 10-чной в n-чную систему счисления
def from_decimal(number, n):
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
def is_valid_num(prompt, base):
    while True:
        num = input(f'{prompt}: ').upper().strip()
        if num.startswith('-'):  # Если число отрицательное
            sign = '-'  # Запминем знак
            num = num[1:]  # Берем число через срез
        else:
            sign = ''
        permissible = True
        for el in num:  # Проверяем посимвольно в границах среза n-чной системы
            if el not in UPPERCASE_LETTERS_AND_DIGITS[:base]:
                permissible = False
        if num != '' and permissible:
            return sign + num  # Возвращаем со знаком
        else:
            print('Некорректный ввод')
            
while True:
    from_base_prompt = 'Введите основание текущей системы счисления'
    from_base = is_valid_base(from_base_prompt)
    to_base_prompt = 'Введите основание новой системы счисления'
    to_base = is_valid_base(to_base_prompt)    
    num_prompt = 'Введите исходное число'
    num = is_valid_num(num_prompt, from_base)
    decimal = to_decimal(num, from_base)  # Промежуточное значение в 10-чнои счислнении
    num_base = from_decimal(decimal, to_base)

    print(f'Число в {to_base}-чной системе счисления равно: {num_base}')

    repet_prompt = 'Повторить конвертацию?'
    if ask_yes_no(repet_prompt) == 'нет':
        print('Выход из программы!')
        break