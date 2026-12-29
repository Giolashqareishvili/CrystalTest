# from dataclasses import dataclass
# @dataclass
# class Product:
#   name: str
#   price: float
# class Cart:
#   def __init__(self) -> None:
#     self._items: list[Product] = []
#   def add(self, product: Product) -> int:
#     self._items.append(product)
#     return len(self._items)
#   def total(self) -> float:
#     return sum(p.price for p in self._items)
#   def first(self) -> Product | None:
#     return self._items[0] if self._items else None
#   def expensive_names(self, min_price: float = 5) -> list[str]:
#     return sorted(p.name for p in self._items if p.price > min_price)
#   def __len__(self) -> int:
#     return len(self._items)
#
# cart = Cart()
# cart.add(Product("წიგნი", 25))
# cart.add(Product("კალამი", 3.5))
# cart.add(Product("რვეული", 6))
#
# print(len(cart))
# print(cart.total())
# print(cart.first())
# print(cart.expensive_names(5))



# def analyze_text(text):
#     words = text.split()
#     word_counts = {}
#     for word in words:
#         word_counts[word] = word_counts.get(word, 0) + 1
#     unique_count = len(set(words))
#     repeated_words = [word for word, count in word_counts.items() if count > 1]
#     return word_counts, unique_count, repeated_words
#
#
# text = "python არის მარტივი და python არის სასიამოვნო"
# word_counts, unique_count, repeated_words = analyze_text(text)
#
# print("სიტყვების რაოდენობა:", word_counts)
# print("განსხვავებული სიტყვები:", unique_count)
# print("განმეორებული სიტყვები:", repeated_words)




# def safe_divide(a, b):
#     try:
#         return int(a) / int(b)
#     except ZeroDivisionError:
#         return "ნულზე გაყოფა არ შეიძლება"
#     except (ValueError, TypeError):
#         return "შეიყვანე რიცხვი"
#
# #
# # print(safe_divide("10", "4"))
# # print(safe_divide(5, 0))
# # print(safe_divide("ათი", 2))

# class BankAccount:
#     def __init__(self, owner):
#         self.owner = owner
#         self.__balance = 0
#
#     @property
#     def balance(self):
#         return self.__balance
#
#     def deposit(self, amount):
#         if amount <= 0:
#             print("თანხა დადებითი უნდა იყოს")
#             return self.__balance
#         self.__balance += amount
#         return self.__balance
#
#     def withdraw(self, amount):
#         if amount > self.__balance:
#             print("არასაკმარისი თანხა")
#             return self.__balance
#         self.__balance -= amount
#         return self.__balance
#
#     def __str__(self):
#         return f"{self.owner}: {self.__balance} ₾"
#
#
# class SavingsAccount(BankAccount):
#     def __init__(self, owner, rate=0.1):
#         super().__init__(owner)
#         self.rate = rate
#
#     def add_interest(self):
#         interest = self.balance * self.rate
#         if interest > 0:
#             self.deposit(interest)
#         return self.balance
#
#
# acc = SavingsAccount("ნინო", 0.1)
# acc.deposit(150)
# print(acc)
# acc.add_interest()
# print(acc)
# acc.withdraw(200)
# acc.withdraw(15)
# print(acc.balance)
# acc.deposit(-10)

#pre 1

# def custom_fizzbuzz(limit):
#     result = []
#     for n in range(1, limit + 1):
#         if n % 3 == 0 and n % 5 == 0:
#             result.append("giorgi")
#         elif n % 3 == 0:
#             result.append("juna")
#         elif n % 5 == 0:
#             result.append("saba")
#         else:
#             result.append(n)
#     return result
#
#
# for item in custom_fizzbuzz(15):
#     print(item)

# 3

# def count_vowels(word):
#     vowels = {"ა", "ე", "ი", "ო", "უ"}
#     return sum(1 for char in word if char in vowels)
#
#
# word = "პროგრამირება"
# print(count_vowels(word))

#4
# def get_grade(score):
#     if score >= 91:
#         return "A"
#     if score >= 71:
#         return "B"
#     if score >= 51:
#         return "C"
#     return "F"
#
#
# scores = [95, 72, 58, 81, 40]
# passed_count = 0
#
# for score in scores:
#     print(f"{score}: {get_grade(score)}")
#     if score >= 51:
#         passed_count += 1
#
# print(f"ჩააბარა: {passed_count}")


#5
# def sum_of_digits(number):
#     total = 0
#     while number > 0:
#         total += number % 10
#         number //= 10
#     return total
#
#
# print(sum_of_digits(4729))