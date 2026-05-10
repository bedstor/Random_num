from random import randint


def main():
    #лёгкая игра
    def game_easy():
        return randint(1, 10)
    #средняя игра
    def game_normal():
        return randint(1, 20)
    #трудная игра
    def game_hard():
        return randint(1, 50)
    # словарь для уровней
    levels = {1: game_easy, 2: game_normal, 3: game_hard}
    # приветсвие и правила игры, главное меню
    while True:
        home = int(input('Привет! Выбери сложность игры:\n1 - легко\n2 - средне\n3 - трудно\n4 - выйти из игры\n'))
        if home == 4:
            print('Пока! Спасибо за игру!')
            break
        if home not in levels:
            print('Выбери корректный уровень!')
            continue
        number = levels[home]()
        attempts = 0
        if home == 1:
            print('Уровень: легко\nУгадай число, которое я загадал от 1 до 10. Во время игры буду подсказывать')

        if home == 2:
            print('Уровень: средне\nУгадай число, которое я загадал от 1 до 20. Во время игры буду подсказывать')

        if home == 3:
            print('Уровень: трудно\nУгадай число, которое я загадал от 1 до 50. Во время игры буду подсказывать')
        while True:
            answer = int(input(''))
            attempts += 1
            if answer == number:
                print('Ты угадал с', attempts, 'попытки', 'Это число', number)
                break
            elif answer < number:
                print('Больше!')
            else:
                print('Меньше!')


if __name__ == "__main__":
    main()