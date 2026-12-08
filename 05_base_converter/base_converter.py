UPPERCASE_LETTERS_AND_DIGITS = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'

def convert_to_n(number, n):
    number_n = []
    if number == 0:
        return '0'
    while number > 0:
        number_n.append(UPPERCASE_LETTERS_AND_DIGITS[number % n])
        number //= n
    number_n.reverse()
    return ''.join(number_n)

num = int(input('Введите число в 10-ричном исчислении: '))
n = int(input('Введите разряд новой системы исчисления: '))
num_n = convert_to_n(num, n)

print(f'Число в {n}-ричной системе исчисления равно: {num_n}')