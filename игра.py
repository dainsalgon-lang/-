import random
import time
import sys


class Character:
    def __init__(self):
        self.health = 100
        self.energy = 80
        self.engineering = 50
        self.intelligence = 60
        self.luck = random.randint(30, 70)
        self.inventory = []
        self.alive = True
        self.moral_points = 0
        self.secrets_found = 0

    def show_stats(self):
        print(f"\n=== ХАРАКТЕРИСТИКИ ===")
        print(f"❤️  Здоровье: {self.health}/100")
        print(f"⚡ Энергия: {self.energy}/100")
        print(f"🔧 Инженерные навыки: {self.engineering}/100")
        print(f"🧠 Интеллект: {self.intelligence}/100")
        print(f"🍀 Удача: {self.luck}/100")
        print(f"⭐ Моральные очки: {self.moral_points}")
        print(f"🔍 Секретов найдено: {self.secrets_found}/3")
        print(f"🎒 Инвентарь: {', '.join(self.inventory) if self.inventory else 'пусто'}")
        print("======================")


def print_slow(text):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(0.02)
    print()


def show_hint():
    print("\n💡 ПОДСКАЗКА: Следите за здоровьем и энергией! Ищите секретные предметы.")
    print("💡 СОВЕТ: Высокие инженерные навыки помогут в ремонте, интеллект - во взломах")
    print("💡 СЕКРЕТ: Попробуйте всегда осматривать помещения - там могут быть полезные вещи")


def game_over(message):
    print(f"\n💀 {message}")
    print("Возможно, в следующий раз повезёт больше!")
    sys.exit()


def good_ending(message):
    print(f"\n🎉 {message}")
    print("Поздравляем с победой!")
    sys.exit()


def check_character(player):
    if player.health <= 0:
        game_over("Вы погибли от потери здоровья.")
    if player.energy <= 0:
        game_over("Вы обессилили и не можете продолжать.")
    if not player.alive:
        game_over("Ваше путешествие завершилось.")


def skill_check(skill_value, difficulty):
    roll = random.randint(1, 100)
    success = roll + skill_value >= difficulty
    print(f"🎲 Бросок: {roll} + {skill_value} vs {difficulty} -> {'УСПЕХ' if success else 'ПРОВАЛ'}")
    return success


def random_event(player):
    events = [
        {
            "name": "Найдены медикаменты",
            "effect": lambda: setattr(player, 'health', min(100, player.health + 20)),
            "message": "Вы нашли аптечку! +20 к здоровью"
        },
        {
            "name": "Короткое замыкание",
            "effect": lambda: setattr(player, 'health', player.health - 15),
            "message": "Вас ударило током! -15 здоровья"
        },
        {
            "name": "Энергетический батончик",
            "effect": lambda: setattr(player, 'energy', min(100, player.energy + 25)),
            "message": "Нашли энергетический батончик! +25 энергии"
        },
        {
            "name": "Техническая документация",
            "effect": lambda: setattr(player, 'engineering', min(100, player.engineering + 10)),
            "message": "Изучили документацию! +10 к инженерным навыкам"
        },
        {
            "name": "Секретный отсек",
            "effect": lambda: (
            player.inventory.append("Ключ карты"), setattr(player, 'secrets_found', player.secrets_found + 1)),
            "message": "Вы нашли секретный ключ доступа! +1 к найденным секретам"
        }
    ]

    if random.random() < 0.3:
        event = random.choice(events)
        print_slow(f"\n⚡ СЛУЧАЙНОЕ СОБЫТИЕ: {event['name']}")
        event['effect']()
        print_slow(event['message'])


def secret_room(player):
    print_slow("\n🔍 ВЫ НАШЛИ СЕКРЕТНУЮ КОМНАТУ!")
    print_slow("Здесь можно улучшить характеристики или найти ценные предметы.")

    if player.secrets_found >= 2:
        print_slow("🎁 За нахождение нескольких секретов вы получаете бонус!")
        player.health = min(100, player.health + 30)
        player.energy = min(100, player.energy + 30)
        print_slow("+30 к здоровью и энергии!")

    choices = [
        "Восстановить здоровье (+40 HP)",
        "Восстановить энергию (+40 Energy)",
        "Улучшить инженерные навыки (+15)",
        "Улучшить интеллект (+15)",
        "Взять специальный инструмент"
    ]

    for i, choice in enumerate(choices, 1):
        print(f"{i} - {choice}")

    try:
        choice = int(input("\nВаш выбор (1-5): "))
        if choice == 1:
            player.health = min(100, player.health + 40)
            print_slow("✅ Здоровье восстановлено!")
        elif choice == 2:
            player.energy = min(100, player.energy + 40)
            print_slow("✅ Энергия восстановлена!")
        elif choice == 3:
            player.engineering = min(100, player.engineering + 15)
            print_slow("✅ Инженерные навыки улучшены!")
        elif choice == 4:
            player.intelligence = min(100, player.intelligence + 15)
            print_slow("✅ Интеллект улучшен!")
        elif choice == 5:
            player.inventory.append("Многофункциональный инструмент")
            print_slow("✅ Вы взяли специальный инструмент!")
        else:
            print_slow("❌ Неверный выбор, комната исчезает...")
    except ValueError:
        print_slow("❌ Введите число от 1 до 5!")


def boss_battle(player):
    print_slow("\n🔥 БОСС: ИСКУССТВЕННЫЙ ИНТЕЛЛЕКТ 'ЦЕНТУРИОН' АКТИВИРОВАН!")
    print_slow("Он пытается уничтожить станцию! Нужно его остановить!")

    boss_health = 100
    turns = 0

    while boss_health > 0 and player.health > 0:
        turns += 1
        print_slow(f"\n--- Ход {turns} ---")
        print_slow(f"Здоровье ЦЕНТУРИОНА: {boss_health}")
        print_slow(f"Ваше здоровье: {player.health}")

        print("\nВаши действия:")
        print("1 - Атаковать взломом (требует интеллекта > 60)")
        print("2 - Отключить питание (требует инженерных навыков > 55)")
        print("3 - Использовать предмет из инвентаря")
        print("4 - Защищаться (восстановить энергию)")
        print("5 - Попытаться убежать (требует удачи)")

        choice = input("\nВаш выбор (1-5): ")

        # Атака босса
        boss_damage = random.randint(10, 25)
        if random.random() < 0.2:
            boss_damage *= 2
            print_slow("💥 ЦЕНТУРИОН наносит критический удар!")

        player.health -= boss_damage
        print_slow(f"ЦЕНТУРИОН атакует! Вы получаете {boss_damage} урона")

        if choice == "1":
            if skill_check(player.intelligence, 70):
                damage = random.randint(20, 35)
                boss_health -= damage
                print_slow(f"✅ Взлом успешен! Нанесено {damage} урона")
            else:
                print_slow("❌ Взлом не удался!")
                player.energy -= 10

        elif choice == "2":
            if skill_check(player.engineering, 65):
                damage = random.randint(25, 40)
                boss_health -= damage
                print_slow(f"✅ Питание отключено! Нанесено {damage} урона")
            else:
                print_slow("❌ Не удалось отключить питание!")
                player.health -= 10

        elif choice == "3":
            if "Взрывчатка" in player.inventory:
                boss_health -= 50
                player.inventory.remove("Взрывчатка")
                print_slow("💣 Использована взрывчатка! Нанесено 50 урона")
            elif "Медикаменты" in player.inventory:
                player.health = min(100, player.health + 30)
                player.inventory.remove("Медикаменты")
                print_slow("💊 Использованы медикаменты! +30 здоровья")
            elif "Многофункциональный инструмент" in player.inventory:
                boss_health -= 40
                print_slow("🔧 Инструмент помог нанести урон! -40 HP боссу")
            else:
                print_slow("❌ Нет подходящих предметов!")

        elif choice == "4":
            player.energy = min(100, player.energy + 20)
            print_slow("🛡️ Вы защищаетесь! +20 энергии")

        elif choice == "5":
            if skill_check(player.luck, 75):
                print_slow("✅ Вам удалось сбежать от босса!")
                return "escaped"
            else:
                print_slow("❌ Не удалось сбежать! Босс атакует с удвоенной силой!")
                player.health -= 20

        else:
            print_slow("❌ Неверный ввод! Вы бездействуете.")

        check_character(player)

        if turns >= 8:
            print_slow("⏰ Время вышло! ЦЕНТУРИОН активирует протокол самоуничтожения!")
            return "timeout"

    if boss_health <= 0:
        print_slow("🎊 ЦЕНТУРИОН ОСТАНОВЛЕН!")
        return "victory"
    else:
        return "defeat"


def puzzle_solve(player):
    print_slow("\n🎯 ГОЛОВОЛОМКА: нужно восстановить энергоснабжение")
    print_slow("Перед вами панель управления с тремя переключателями")
    print_slow("💡 ПОДСКАЗКА: Попробуйте последовательность 2-1-3")

    correct_sequence = [2, 1, 3]
    attempts = 3

    while attempts > 0:
        print(f"\nПопыток осталось: {attempts}")
        try:
            sequence = []
            for i in range(3):
                choice = int(input(f"Переключатель {i + 1} (1-3): "))
                if choice < 1 or choice > 3:
                    print("❌ Только числа 1, 2 или 3!")
                    continue
                sequence.append(choice)

            if sequence == correct_sequence:
                print_slow("✅ Последовательность верна! Энергия восстановлена!")
                player.engineering += 15
                player.intelligence += 10
                return True
            else:
                attempts -= 1
                print_slow("❌ Неверная последовательность!")
                player.energy -= 10
        except ValueError:
            print_slow("❌ Введите числа от 1 до 3!")

    print_slow("💥 Система блокируется из-за многочисленных ошибок!")
    player.health -= 20
    return False


def main():
    player = Character()

    print_slow("🚀 ДОБРО ПОЖАЛОВАТЬ НА КОСМИЧЕСКУЮ СТАНЦИЮ 'ПРОМЕТЕЙ'!")
    print_slow("Вы - инженер станции. Внезапно срабатывает аварийная сигнализация!")
    print_slow("Система жизнеобеспечения выходит из строя. Нужно действовать быстро!")

    show_hint()

    # Сцена 1: Реактор
    print_slow("\n=== СЦЕНА 1: РЕАКТОРНЫЙ ОТСЕК ===")
    print_slow("Перед вами перегревающийся реактор. Что будете делать?")
    print("1 - Попытаться починить вручную (требует энергии)")
    print("2 - Использовать аварийный протокол (требует инженерных навыков)")
    print("3 - Бежать в другой отсек")
    print("4 - Осмотреть помещение (шанс найти предмет)")
    print("5 - Искать секретный отсек (требует удачи)")

    choice = input("\nВаш выбор (1-5): ")

    if choice == "1":
        player.energy -= 30
        if skill_check(player.engineering, 60):
            print_slow("✅ Вы успешно стабилизировали реактор!")
            player.engineering += 10
            player.inventory.append("Стабилизатор")
        else:
            print_slow("❌ Вам не хватило навыков! Реактор взрывается.")
            player.health -= 50

    elif choice == "2":
        if skill_check(player.engineering, 70):
            print_slow("✅ Аварийный протокол сработал! Реактор стабилизирован.")
            player.intelligence += 5
        else:
            print_slow("❌ Ваших навыков недостаточно! Произошёл сбой.")
            player.health -= 30

    elif choice == "3":
        print_slow("⚠️ Вы убежали, но ситуация ухудшилась.")
        player.health -= 20

    elif choice == "4":
        if skill_check(player.luck, 50):
            print_slow("🎁 Вы нашли взрывчатку! Может пригодиться.")
            player.inventory.append("Взрывчатка")
        else:
            print_slow("❌ Вы ничего не нашли и потеряли время.")
            player.energy -= 15

    elif choice == "5":
        if skill_check(player.luck, 80):
            secret_room(player)
        else:
            print_slow("❌ Секретный отсек не найден.")
            player.energy -= 10

    else:
        print_slow("❌ Неверный ввод! Вы бездействуете.")
        player.health -= 10

    check_character(player)
    random_event(player)
    player.show_stats()

    # Сцена 2: Коридор с головоломкой
    print_slow("\n=== СЦЕНА 2: ЦЕНТРАЛЬНЫЙ КОРИДОР ===")
    print_slow("В коридоре пожар! Нужно восстановить энергоснабжение для систем тушения.")

    if puzzle_solve(player):
        print_slow("✅ Пожар потушен! Путь свободен.")
        player.moral_points += 10
    else:
        print_slow("❌ Пожар усиливается! Нужно прорываться.")
        player.health -= 25

    check_character(player)
    player.show_stats()

    # Сцена 3: Медицинский отсек
    print_slow("\n=== СЦЕНА 3: МЕДИЦИНСКИЙ ОТСЕК ===")
    print_slow("Вы находите раненого ученого. Он просит помощи.")
    print("1 - Помочь ученому (потратить время и ресурсы)")
    print("2 - Пройти мимо (сохранить ресурсы)")
    print("3 - Забрать медикаменты и уйти")
    print("4 - Осмотреть отсек (поиск секретов)")

    choice = input("\nВаш выбор (1-4): ")

    if choice == "1":
        if player.health >= 40 and player.energy >= 30:
            print_slow("✅ Вы помогли ученому. Он дает вам важную информацию.")
            player.moral_points += 20
            player.intelligence += 15
            player.inventory.append("Код доступа")
        else:
            print_slow("❌ Вам не хватило ресурсов помочь.")
            player.health -= 15

    elif choice == "2":
        print_slow("⚠️ Вы прошли мимо. Ученый проклинает вас.")
        player.moral_points -= 10

    elif choice == "3":
        print_slow("🎁 Вы забрали медикаменты.")
        player.inventory.append("Медикаменты")
        player.moral_points -= 15

    elif choice == "4":
        if skill_check(player.luck, 70):
            print_slow("🔍 Вы нашли секретный медицинский отсек!")
            player.inventory.append("Улучшенные медикаменты")
            player.secrets_found += 1
            print_slow("+ Улучшенные медикаменты добавлены в инвентарь!")
        else:
            print_slow("❌ Ничего не найдено.")

    check_character(player)
    random_event(player)
    player.show_stats()

    # Сцена 4: Битва с боссом
    print_slow("\n=== СЦЕНА 4: ЦЕНТР УПРАВЛЕНИЯ ===")
    print_slow("💡 ПОДСКАЗКА: Используйте предметы из инвентаря в бою!")

    boss_result = boss_battle(player)

    if boss_result == "victory":
        print_slow("🎊 ИИ остановлен! Станция спасена!")
        player.moral_points += 30
    elif boss_result == "escaped":
        print_slow("🏃 Вы сбежали, но станция всё ещё в опасности!")
        player.moral_points -= 10
    else:
        game_over("ЦЕНТУРИОН уничтожил станцию!")

    # Финальная сцена с множеством вариантов
    print_slow("\n=== ФИНАЛЬНАЯ СЦЕНА: СПАСАТЕЛЬНЫЕ КАПСУЛЫ ===")
    print_slow("Вы у спасательных капсул, но система заблокирована!")

    # Разные финалы в зависимости от достижений
    if player.moral_points >= 30 and "Код доступа" in player.inventory and player.secrets_found >= 2:
        print_slow("🏆 ИДЕАЛЬНАЯ КОНЦОВКА: Вы спасли всех и нашли все секреты!")
        good_ending("ВЫ СТАЛИ ГЕРОЕМ СТАНЦИИ! Все члены экипажа спасены!")

    elif player.moral_points >= 30 and "Код доступа" in player.inventory:
        print_slow("✅ Ученый, которого вы спасли, помогает открыть все капсулы!")
        good_ending("ГЕРОИЧЕСКАЯ ПОБЕДА! Вы спасли всю команду станции!")

    elif player.moral_points >= 20 and player.secrets_found >= 1:
        print_slow("✅ Ваши благородные поступки и находчивость помогли спасти людей.")
        good_ending("Вы спаслись с группой выживших!")

    elif player.health >= 50 and player.energy >= 40:
        print_slow("⚠️ Вы спасаетесь в одиночку.")
        if player.moral_points >= 0:
            good_ending("Вы выжили, но в одиночестве.")
        else:
            game_over("Вы спаслись, но вас ждет суд за оставление команды.")

    elif "Взрывчатка" in player.inventory:
        print_slow("💣 Используете взрывчатку чтобы пробиться к капсуле!")
        if skill_check(player.luck, 60):
            good_ending("Вы сбежали с помощью взрывчатки!")
        else:
            game_over("Взрывчатка сработала неправильно!")

    elif "Многофункциональный инструмент" in player.inventory:
        print_slow("🔧 Используете инструмент чтобы взломать капсулу!")
        good_ending("Вы сбежали благодаря своему инструменту!")

    else:
        game_over("Вам не хватило ресурсов для спасения.")


if __name__ == "__main__":
    main()