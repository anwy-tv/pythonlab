# базовый класс игровой предмет (название вес прочность СТРОГО ОТ 0 ДО 100) если прочность 0 - предмет ломается
# если прочность 0 - предмет ломается и его нельзя использовать
# классы наследники: оружие, броня и зелье
# класс персонаж который будет использовать эти предметы
# оружие: добавляется показатель урона, при использовании снижается прочность
# броня: поглощает часть урона (метод нанести урон например), теряет прочность, но повышавет показатель прочности
# зелье: полностью восстанавливает все характеристики и атрибуты
# метод: персонаж в игре активирует предмет: броня надевается на героя, оружие наносит удары по кому-то
# зелье восстанавливает
# создать меню и пару кастомных исключений

class DurabilityException(Exception):
    pass

class WeightException(Exception):
    pass

class BrokenItemException(Exception):
    pass

class EmptyInventoryException(Exception):
    pass

class Item:
    def __init__(self, name, weight, durability):
        if durability <= 0 or durability >= 100:
            raise DurabilityException("прочность должна быть в интервале от 0 до 100")
        if weight < 0:
            raise WeightException("вес не может быть отрицательным")
        self.name = name
        self.weight = weight
        self.durability = durability

    def is_broken(self):
        return self.durability <= 0

class Weapon(Item):
    def __init__(self, name, weight, durability, damage):
        super().__init__(name, weight, durability)
        self.damage = damage

    def use(self, target):
        if self.is_broken():
            raise BrokenItemException(f"{self.name} сломано и не может быть использовано")
        target.take_damage(self.damage)
        self.durability -= 10
        if self.durability < 0:
            self.durability = 0
        print(f"{self.name} наносит {self.damage} урона. Осталось прочности: {self.durability}")

class Armor(Item):
    def __init__(self, name, weight, durability, defense):
        super().__init__(name, weight, durability)
        self.defense = defense

    def absorb(self, damage):
        if self.is_broken():
            return 0
        absorbed = min(self.defense, damage)
        self.durability -= absorbed
        if self.durability < 0:
            self.durability = 0
        return absorbed

class Potion(Item):
    def __init__(self, name, weight, durability):
        super().__init__(name, weight, durability)

    def use(self, character):
        if self.is_broken():
            raise BrokenItemException(f"{self.name} уже использовано")
        character.health = character.max_health
        self.durability = 0
        print(f"{character.name} использовал {self.name} и полностью восстановил здоровье")

class Character:
    def __init__(self, name, max_health):
        if max_health < 0 or max_health > 100:
            raise ValueError("HP должно быть от 0 до 100")
        self.name = name
        self.max_health = max_health
        self.health = max_health
        self.inventory = []
        self.equipped_weapon = None
        self.equipped_armor = None

    def add_item(self, item):
        self.inventory.append(item)

    def remove_item(self, item_name):
        for i, item in enumerate(self.inventory):
            if item.name == item_name:
                return self.inventory.pop(i)
        raise EmptyInventoryException(f"предмет {item_name} не найден в инвентаре")

    def equip(self, item_name):
        try:
            item = self.remove_item(item_name)
        except EmptyInventoryException as e:
            print(e)
            return

        if isinstance(item, Weapon):
            if self.equipped_weapon:
                self.inventory.append(self.equipped_weapon)
            self.equipped_weapon = item
            print(f"экипировано оружие: {item.name}")
        elif isinstance(item, Armor):
            if self.equipped_armor:
                self.inventory.append(self.equipped_armor)
            self.equipped_armor = item
            print(f"экипирована броня: {item.name}")
        else:
            self.inventory.append(item)
            print("зелье нельзя экипировать, используйте его")

    def take_damage(self, amount):
        absorbed = 0
        if self.equipped_armor and not self.equipped_armor.is_broken():
            absorbed = self.equipped_armor.absorb(amount)
        real_damage = amount - absorbed
        self.health -= real_damage
        if self.health < 0:
            self.health = 0
        print(f"{self.name} получил {real_damage} урона (поглощено {absorbed}). HP: {self.health}")

    def attack(self, target):
        if not self.equipped_weapon:
            print("оружие не экипировано")
            return
        try:
            self.equipped_weapon.use(target)
        except BrokenItemException as e:
            print(e)

    def use_potion(self, potion_name):
        try:
            potion = self.remove_item(potion_name)
        except EmptyInventoryException as e:
            print(e)
            return
        if not isinstance(potion, Potion):
            print("этот предмет не является зельем")
            self.inventory.append(potion)
            return
        try:
            potion.use(self)
        except BrokenItemException as e:
            print(e)

    def status(self):
        print(f"\n{self.name}: HP {self.health}/{self.max_health}")
        print(f"оружие: {self.equipped_weapon.name if self.equipped_weapon else 'нет'}")
        print(f"броня: {self.equipped_armor.name if self.equipped_armor else 'нет'}")
        print(f"инвентарь: {[i.name for i in self.inventory]}")

def menu():
    characters = {}
    items_db = {}
    while True:
        print("\nМЕНЮ")
        print("1. создать персонажа")
        print("2. создать предмет")
        print("3. добавить предмет в инвентарь")
        print("4. экипировать предмет")
        print("5. атаковать другого персонажа")
        print("6. использовать зелье")
        print("7. статус персонажа")
        print("0. выход")

        try:
            choice = int(input("выбор: "))
        except ValueError:
            print("введите число")
            continue

        if choice == 1:
            name = input("имя персонажа: ")
            while True:
                try:
                    hp = int(input("максимум HP (0-100): "))
                    characters[name] = Character(name, hp)
                    print(f"персонаж {name} создан")
                    break
                except ValueError:
                    print("неправильный диапазон или формат. введите снова")

        elif choice == 2:
            print("1 - оружие, 2 - броня, 3 - зелье")
            t = input("тип: ")
            name = input("название: ")
            try:
                weight = int(input("вес: "))
                durability = int(input("прочность (0-100): "))

                if t == "1":
                    damage = int(input("урон: "))
                    items_db[name] = Weapon(name, weight, durability, damage)
                elif t == "2":
                    defense = int(input("защита: "))
                    items_db[name] = Armor(name, weight, durability, defense)
                elif t == "3":
                    items_db[name] = Potion(name, weight, durability)
                else:
                    print("неверный тип")
                    continue
                print(f"предмет {name} создан")
            except (ValueError, DurabilityException, WeightException) as e:
                print(f"ошибка: {e}")

        elif choice == 3:
            char_name = input("имя персонажа: ")
            item_name = input("название предмета: ")
            if char_name not in characters or item_name not in items_db:
                print("персонаж или предмет не найдены")
                continue
            characters[char_name].add_item(items_db[item_name])
            print("предмет добавлен")

        elif choice == 4:
            char_name = input("имя персонажа: ")
            item_name = input("что экипировать: ")
            if char_name in characters:
                characters[char_name].equip(item_name)
            else:
                print("персонаж не найден")

        elif choice == 5:
            attacker_name = input("кто атакует: ")
            target_name = input("кого атакует: ")
            if attacker_name in characters and target_name in characters:
                characters[attacker_name].attack(characters[target_name])
            else:
                print("персонаж не найден")

        elif choice == 6:
            char_name = input("имя персонажа: ")
            potion_name = input("какое зелье: ")
            if char_name in characters:
                characters[char_name].use_potion(potion_name)
            else:
                print("персонаж не найден")

        elif choice == 7:
            char_name = input("имя персонажа: ")
            if char_name in characters:
                characters[char_name].status()
            else:
                print("персонаж не найден")

        elif choice == 0:
            break
        else:
            print("нет такого пункта")

menu()