#1 დავალება

# class Character:
#     beats = ""
#
#     def __init__(self, name, health, power):
#         self.name = name
#         self.health = health
#         self.power = power
#
#     def attack(self, opponent):
#         damage = self.power * 2 if type(opponent).__name__ == self.beats else self.power
#         opponent.health = max(0, opponent.health - damage)
#         print(f"{self.name} უტევს {opponent.name}-ს (-{damage} HP) -> {opponent.name}: {opponent.health} HP")
#
# class Warrior(Character):
#     beats = "Mage"
#
#     def __init__(self, name, health=100, power=20):
#         super().__init__(name, health, power)
#
# class Mage(Character):
#     beats = "Archer"
#
#     def __init__(self, name, health=100, power=20):
#         super().__init__(name, health, power)
#
#
# class Archer(Character):
#     beats = "Warrior"
#
#     def __init__(self, name, health=100, power=20):
#         super().__init__(name, health, power)
#
#
# def fight(hero1, hero2):
#     print(f"\n--- {hero1.name} ({type(hero1).__name__}) VS {hero2.name} ({type(hero2).__name__}) ---")
#     while hero1.health > 0 and hero2.health > 0:
#         hero1.attack(hero2)
#         if hero2.health == 0:
#             print(f"გამარჯვებული: {hero1.name} | დამარცხებული: {hero2.name}")
#             break
#
#         hero2.attack(hero1)
#         if hero1.health == 0:
#             print(f"გამარჯვებული: {hero2.name} | დამარცხებული: {hero1.name}")
#             break
#
#
#
# fight(Warrior("არაგორნი"), Mage("გენდალფი"))
# fight(Mage("გენდალფი"), Archer("ლეგოლასი"))
# fight(Archer("ლეგოლასი"), Warrior("არაგორნი"))

#2 დავალება
# class Monster:
#     def __init__(self, name, monster_type, level):
#         self.name = name
#         self.monster_type = monster_type
#         self.level = level
#
#     @classmethod
#     def create_from_level(cls, level, name="მეგობარი"):
#         if level <= 3:
#             monster_type = "მებაღე მონსტრი"
#         elif level <= 6:
#             monster_type = "მზარეული მონსტრი"
#         elif level <= 9:
#             monster_type = "მკურნალი მონსტრი"
#         else:
#             monster_type = "მაშველი მონსტრი"
#
#         return cls(name, monster_type, level)
#
#     def __str__(self):
#         return f"{self.name} — {self.monster_type} (დონე: {self.level})"
#
# monsters_data = [
#     ("ბუბუ", 1),
#     ("ფუმფულა", 2),
#     ("თავგასა", 3),
#     ("ციკლოპა", 4),
#     ("კოკო", 5),
#     ("ღრუბელა", 6),
#     ("ჯუნჯგლა", 7),
#     ("გულთბილა", 8),
#     ("ნიავა", 9),
#     ("ჭკვიანა", 10),
# ]
#
# monsters = [Monster.create_from_level(level, name) for name, level in monsters_data]
#
# for monster in monsters:
#     print(monster)

#3 დავალება

# import random
#
#
# class SlotMachine:
#     def __init__(self, symbols):
#         self.symbols = symbols
#
#     @staticmethod
#     def generate_symbols(symbols):
#         return [random.choice(symbols) for _ in range(3)]
#
#     @classmethod
#     def from_difficulty(cls, level):
#         difficulties = {
#             "easy": ["#", "@", "*"],
#             "medium": ["#", "@", "*", "$", "!"],
#             "hard": ["#", "@", "*", "$", "!", "^", "_", ")("],
#         }
#         return cls(difficulties.get(level, difficulties["medium"]))
#
#     def spin(self):
#         result = self.generate_symbols(self.symbols)
#         print(" | ".join(result))
#
#         if result[0] == result[1] == result[2]:
#             print("გილოცავ! მოიგე!")
#             return True
#
#         print("სცადე კიდევ ერთხელ.")
#         return False
#
# for level in ("easy", "medium", "hard"):
#     print(f"\n--- სირთულე: {level} ---")
#     slot = SlotMachine.from_difficulty(level)
#     for _ in range(3):
#         slot.spin()

#4 დავალება

# import random
#
#
# class Hero:
#     def __init__(self, name, health=100, score=0):
#         self.name = name
#         self.__health = health
#         self.__score = score
#
#     @property
#     def health(self):
#         return self.__health
#
#     @property
#     def score(self):
#         return self.__score
#
#     @staticmethod
#     def random_event():
#         if random.choice([True, False]):
#             return ("score", random.randint(10, 30))
#         return ("damage", random.randint(15, 35))
#
#     @classmethod
#     def from_name(cls, name):
#         return cls(name)
#
#     def add_score(self, points):
#         self.__score += points
#
#     def take_damage(self, damage):
#         self.__health = max(0, self.__health - damage)
#
#     def play_turn(self):
#         event_type, value = self.random_event()
#         if event_type == "score":
#             self.add_score(value)
#             print(f"{self.name}: ქულა გაიზარდა | ქულა: {self.__score}, სიცოცხლე: {self.__health}")
#         else:
#             self.take_damage(value)
#             print(f"{self.name}: დაზიანდი | ქულა: {self.__score}, სიცოცხლე: {self.__health}")
#
#
# class SuperHero(Hero):
#     def __init__(self, name, health=100, score=0, extra_power=10):
#         super().__init__(name, health, score)
#         self.extra_power = extra_power
#
#     def add_score(self, points):
#         super().add_score(points + self.extra_power)
#
#     def take_damage(self, damage):
#         reduced_damage = max(0, damage - self.extra_power)
#         super().take_damage(reduced_damage)
#
#
# def play_game(hero):
#     print(f"\n--- თამაში დაიწყო: {hero.name} ({type(hero).__name__}) ---")
#     while hero.health > 0:
#         hero.play_turn()
#     print(f"თამაში დასრულდა! {hero.name}-ის საბოლოო ქულა: {hero.score}")
#
# hero = Hero.from_name("დავითი")
# super_hero = SuperHero.from_name("თორი")
#
# play_game(hero)
# play_game(super_hero)

#5 დავალება

# import random
#
#
# class Card:
#     def __init__(self, rank, suit):
#         self.rank = rank
#         self.suit = suit
#
#     def __str__(self):
#         return f"{self.rank} {self.suit}"
#
#
# class Deck:
#     def __init__(self, cards):
#         self.__cards = cards
#
#     @classmethod
#     def create_standard_deck(cls):
#         ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
#         suits = ["ყვავი", "გული", "აგური", "ჯვარი"]
#         cards = [Card(rank, suit) for suit in suits for rank in ranks]
#         return cls(cards)
#
#     @staticmethod
#     def shuffle(cards):
#         random.shuffle(cards)
#
#     def shuffle_deck(self):
#         self.shuffle(self.__cards)
#
#     def deal(self, count=5):
#         return [self.__cards.pop() for _ in range(count)]
#
#
# def has_pair(hand):
#     ranks = [card.rank for card in hand]
#     return len(ranks) != len(set(ranks))
#
# deck = Deck.create_standard_deck()
# deck.shuffle_deck()
# hand = deck.deal(5)
#
# print("მოთამაშის 5 კარტი:")
# for card in hand:
#     print(card)
#
# if has_pair(hand):
#     print("ნაპოვნია: ორი ერთნაირი კარტი!")
# else:
#     print("მარტივი კომბინაცია არ არის.")
