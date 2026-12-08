import random

categories_ru = [
    'ЖИВОТНЫЕ', 'КОСМОС', 'ПРИРОДА', 'ЕДА И НАПИТКИ', 'ТЕХНИКА',
    'ТРАНСПОРТ', 'ПРОФЕССИИ', 'ГЕОГРАФИЯ', 'ДРАГОЦЕННОСТИ', 'РАЗВЛЕЧЕНИЯ'
]
words_ru = [
    ['ДЕЛЬФИН', 'ХАМЕЛЕОН', 'ЧЕРЕПАХА', 'ЛЕОПАРД', 'ПИНГВИН'],          # 0: ЖИВОТНЫЕ
    ['ГАЛАКТИКА', 'ЮПИТЕР', 'МЕТЕОРИТ', 'ТЕЛЕСКОП', 'ЗВЕЗДОПАД'],      # 1: КОСМОС
    ['ВУЛКАН', 'УРАГАН', 'ВОДОПАД', 'РАДУГА', 'СНЕЖИНКА'],             # 2: ПРИРОДА
    ['АПЕЛЬСИН', 'ЕЖЕВИКА', 'ШОКОЛАД', 'КАРАМЕЛЬ', 'ЛИМОНАД'],         # 3: ЕДА И НАПИТКИ
    ['ХОЛОДИЛЬНИК', 'КОМПЬЮТЕР', 'МИКРОФОН', 'ФОТОАППАРАТ', 'ПЫЛЕСОС'],# 4: ТЕХНИКА
    ['ПАРУСНИК', 'САМОЛЕТ', 'ВЕРТОЛЕТ', 'ВЕЛОСИПЕД', 'ЭЛЕКТРОВОЗ'],    # 5: ТРАНСПОРТ
    ['КАПИТАН', 'АРХИТЕКТОР', 'КОСМОНАВТ', 'ХУДОЖНИК', 'ПРОГРАММИСТ'], # 6: ПРОФЕССИИ
    ['ЭВЕРЕСТ', 'ОКЕАН', 'ГОРИЗОНТ', 'ПУСТЫНЯ', 'ПОЛУОСТРОВ'],         # 7: ГЕОГРАФИЯ
    ['ИЗУМРУД', 'ЯНТАРЬ', 'ЖЕМЧУЖИНА', 'БРИЛЛИАНТ', 'САПФИР'],         # 8: ДРАГОЦЕННОСТИ
    ['ШАХМАТЫ', 'ЦИРК', 'ФЕЙЕРВЕРК', 'КАЛЕЙДОСКОП', 'ЛАБИРИНТ']        # 9: РАЗВЛЕЧЕНИЯ
]
categories_en = [
    'ANIMALS', 'SPACE', 'NATURE', 'FOOD AND DRINKS', 'TECHNOLOGY',
    'TRANSPORT', 'PROFESSIONS', 'GEOGRAPHY', 'JEWELRY', 'ENTERTAINMENT'
]
words_en = [
    ['DOLPHIN', 'CHAMELEON', 'TURTLE', 'LEOPARD', 'PENGUIN'],          # 0: ANIMALS
    ['GALAXY', 'JUPITER', 'METEORITE', 'TELESCOPE', 'STARFALL'],       # 1: SPACE
    ['VOLCANO', 'HURRICANE', 'WATERFALL', 'RAINBOW', 'SNOWFLAKE'],     # 2: NATURE
    ['ORANGE', 'BLACKBERRY', 'CHOCOLATE', 'CARAMEL', 'LEMONADE'],      # 3: FOOD & DRINKS
    ['REFRIGERATOR', 'COMPUTER', 'MICROPHONE', 'CAMERA', 'VACUUM'],    # 4: TECH
    ['SAILBOAT', 'AIRPLANE', 'HELICOPTER', 'BICYCLE', 'LOCOMOTIVE'],   # 5: TRANSPORT
    ['CAPTAIN', 'ARCHITECT', 'ASTRONAUT', 'ARTIST', 'PROGRAMMER'],     # 6: PROFESSIONS
    ['EVEREST', 'OCEAN', 'HORIZON', 'DESERT', 'PENINSULA'],            # 7: GEOGRAPHY
    ['EMERALD', 'AMBER', 'PEARL', 'DIAMOND', 'SAPPHIRE'],              # 8: GEMS
    ['CHESS', 'CIRCUS', 'FIREWORKS', 'KALEIDOSCOPE', 'LABYRINTH']      # 9: ENTERTAINMENT
]

# БЛОК ФУНКЦИЙ 
# Функция выбора языка и проверки ввода
def choose_language(promt):
    while True:
        lang = input(f'{promt}: ').lower().strip()
        if lang in ['ру', 'en']:
            return lang
        else:
            print()
            print('Некорректный ввод / Incorrect input')
            print()
            
# Функция выбора языка и проверки ввода
def ask_yes_no(prompt):
    while True:
        correct_input = input(f'{prompt}: ').lower().strip()
        if correct_input in ['да', 'нет', 'yes', 'no']:
            break
        else:
            if language == 'ру':
                print('Некорректный ввод, введите Да или Нет')
            else:
                print('Incorrect input, YES or NO')
    return correct_input

# Функция получения случайного слова для угадывания
def get_word():
    if language == 'ру':
        cat_inx = random.randint(0, len(categories_ru) - 1)
        return random.choice(words_ru[cat_inx]), categories_ru[cat_inx]
    else:
        cat_inx = random.randint(0, len(categories_en) - 1)
        return random.choice(words_en[cat_inx]), categories_en[cat_inx]

# функция получения текущего состояния
def display_hangman(tries):
    stages = [  # финальное состояние: голова, торс, обе руки, обе ноги
                '''
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |     / \\
                   -
                ''',
                # голова, торс, обе руки, одна нога
                '''
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |     / 
                   -
                ''',
                # голова, торс, обе руки
                '''
                   --------
                   |      |
                   |      O
                   |     \\|/
                   |      |
                   |      
                   -
                ''',
                # голова, торс и одна рука
                '''
                   --------
                   |      |
                   |      O
                   |     \\|
                   |      |
                   |     
                   -
                ''',
                # голова и торс
                '''
                   --------
                   |      |
                   |      O
                   |      |
                   |      |
                   |     
                   -
                ''',
                # голова
                '''
                   --------
                   |      |
                   |      O
                   |    
                   |      
                   |     
                   -
                ''',
                # начальное состояние
                '''
                   --------
                   |      |
                   |      
                   |    
                   |      
                   |     
                   -
                '''
    ]
    return stages[tries]

# Функция проверки ввода символов
def is_valid_guess_simbols(prompt):
    while True:
        flag = True
        simbols = input(f'{prompt}: ').upper().strip()
        if language == 'ру':
            for let in simbols:
                if ord(let) not in range(1040, 1072) and ord(let) != 1025: #  Проверка на принадлежность введенного символа русскому алфавиту
                    flag = False
            if simbols != '' and flag: # Итоговая проверка в т.ч. проверка на пустоту, отдельная проверка Ё
                return simbols
            else:
                print('Некорректный ввод! Введите букву или слово русского алфавита')
        else:
            for let in simbols:
                if ord(let) not in range(65, 91): #  Проверка на принадлеэность введенного символа английскому алфавиту
                    flag = False
            if simbols != '' and flag:
                return simbols
            else:
                print('Incorrect input! Please enter a letter or word from the english alphabet')
                
# Функция основной игры            
def play(word):
    tries = 6 #  количество попыток
    guessed_letters = [] #  список уже названных букв
    guessed_words = [] #  список уже названных слов
    word_completion = ['_'] * len(word) #  строка, содержащая символы _ на каждую неоткрытую букву задуманного слова
    print()
    if language == 'ру':
        print('Привет! Давайте сыграем в угадайку слов!')
        print()
        open_letters_prompt = 'Хотите начать игру с открытыми первой и последней буквами?'
    else:
        print('Hi! Let’s play a word-guessing game!')
        print()
        open_letters_prompt = 'Would you like to start the game with the first and last letters revealed?'
    open_letters = ask_yes_no(open_letters_prompt)
    if open_letters in ['да', 'yes']:
        for open_let in (word[0] + word[-1]): #  Открытие и добавление первой и последней букв в список названных букв, + открытие если первая или последня буква повторяются в слове
            if open_let not in guessed_letters:
                guessed_letters.append(open_let)
            for inx, let in enumerate(word): #  Нахождение идекса буквы в слове
                if open_let == let:
                    word_completion[inx] = open_let
    guessed = False #  сигнальная метка
    while True:
        print(display_hangman(tries))
        if language == 'ру':
            print(f'Загаданное слово: {" ".join(word_completion)}')
            print(f'Оставшиеся попытки: {tries}')
            print(f'Введенные буквы: {" ".join(guessed_letters)}')
            print(f'Введенные слова: {" ".join(guessed_words)}')
            if tries <= 2: #  Подсказка к какой категории принадлежит загаданное слово при оставшихся попытках меньше либо равно 2
                print(f'Подсказка: загаданное слово из категории - {categories}')
                
        else:
            print(f'The hidden word: {" ".join(word_completion)}')
            print(f'Remaining attempts: {tries}')
            print(f'Entered letters: {" ".join(guessed_letters)}')
            print(f'Entered words: {" ".join(guessed_words)}')
            if tries <= 2:
                print(f'Hint: the hidden word is from the category - {categories}')
                
        print()
        if language == 'ру':
            guess_simbols_prompt = 'Введите букву или слово'
        else:
            guess_simbols_prompt = 'Enter a letter or a word'
        guess_simbols = is_valid_guess_simbols(guess_simbols_prompt)
        if guess_simbols in guessed_letters or guess_simbols in guessed_words: #  Проверка на вхождение буквы или слова в списки уже названных
            if language == 'ру':
                print('Вы это уже вводили, попробуйте другое!')
            else:
                print('You’ve already entered this; try something else!')
            continue
        if len(guess_simbols) == 1:
            if guess_simbols in word:
                for inx, let in enumerate(word): #  Нахождение идекса буквы в слове
                    if let == guess_simbols:
                        word_completion[inx] = guess_simbols #  замена '_' на угаданную букву
                guessed_letters.append(guess_simbols) #  Добавление буквы в список уже названных
                if language == 'ру':
                    print('Такая буква есть')
                else:
                    print('That letter is present')
                if ''.join(word_completion) == word: #  Возврат функции если все буквы угаданы
                    guessed = True
                    return guessed
            else: #  Списание попытки если буква не угадана
                if language == 'ру':
                    print('Такой буквы нет')
                else:
                    print('There is no such letter')
                tries -= 1
                guessed_letters.append(guess_simbols)
                if tries == 0:
                    print(display_hangman(tries))
                    return guessed
        else:
            if guess_simbols == word: #  Возврат функции если слово угадано
                guessed = True
                return guessed
            else: #  Списание попытки если слово не угадано
                if language == 'ру':
                    print('Неверное слово')
                else:
                    print('Incorrect word')
                tries -= 1
                guessed_words.append(guess_simbols)
                if tries == 0:
                    print(display_hangman(tries))
                    return guessed

# БЛОК ОСНОВНОЙ ПРОГРАММЫ
print()
choose_lang_prompt = (
    'Выберите язык / Choose the language:\n'
    'Русский язык - введите РУ\n'
    'English language - enter EN\n'
    'Введите / Enter'
)
language = choose_language(choose_lang_prompt)
if language == 'ру': #  Текс в зависимости от выбранного языка
    while True:
        word, categories = get_word() #  Получение случайного слова для угадывания
        if play(word): #  Вызов/возврат функции основной игры в случае угадывания всех букв или слова
            print()
            print('Поздравляем, вы угадали слово! Вы победили!')
            print(f'Загаданное слово: {word}')
        else: #  В случае неугадывания
            print('Вы проиграли!')
            print(f'Загаданное слово: {word}')
        #  Повторная игра
        repet_prompt = 'Сыграем еще раз?'
        if ask_yes_no(repet_prompt) in ['нет', 'no']: #  Вызов/возврат функции ввода и проверки Да / нет
            print('Игра окончена!')
            break
else:
    while True:
        word, categories = get_word()
        if play(word):
            print()
            print('Congratulations, YOU WIN!')
            print(f'The hidden word: {word}')
        else:
            print('YOU LOSE!')
            print(f'The hidden word: {word}')
        
        repet_prompt = 'Another game?'
        if ask_yes_no(repet_prompt) in ['нет', 'no']:
            print('Game over!')
            break