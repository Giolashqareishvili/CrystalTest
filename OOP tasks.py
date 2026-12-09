#1 ამოცანა 1
# შექმენი კლასი BankAccount, რომელსაც ექნება:
#
# დახურული ატრიბუტები: __balance, __owner.
#
# მეთოდი deposit(amount) – თანხის დამატება.
#
# მეთოდი withdraw(amount) – თანხის გამოტანა (არ უნდა გადავიდეს მინუსში).
#
# მეთოდი get_balance() – მხოლოდ წაკითხვისთვის.
#
# დაწერე კოდი ისე, რომ მომხმარებელს პირდაპირ __balance-ზე წვდომა არ ჰქონდეს.

# class BankAccount:
#
#   def __init__(self, owner, balance=0):
#     self.__owner = owner
#     self.__balance = balance if balance >= 0 else 0
#
#   def deposit(self, amount):
#     if amount <= 0:
#       print("შესატანი თანხა უნდა იყოს 0-ზე მეტი!")
#       return
#     self.__balance += amount
#     print(f"ჩაირიცხა {amount} ლარი.")
#
#   def withdraw(self, amount):
#     if amount <= 0:
#       print("გასატანი თანხა უნდა იყოს 0-ზე მეტი!")
#       return
#     if amount > self.__balance:
#       print("არასაკმარისი თანხა!")
#       return
#     self.__balance -= amount
#     print(f"გამოტანა {amount} ლარი.")
#
#   def get_balance(self):
#     return self.__balance
#
#
# acc = BankAccount("გიორგი", 200)
# acc.deposit(100)
# acc.withdraw(50)
# acc.withdraw(500)
# print("ბალანსი:", acc.get_balance())

#2 ამოცანა 2
# შექმენი კლასი ShoppingCart, რომელსაც ექნება:
#
# ატრიბუტი items (სიაში პროდუქტების რაოდენობა).
#
# __len__() დააბრუნებს პროდუქტების რაოდენობას.
#
# __eq__() ორი კალათის შედარება – აბრუნებს True, თუ რაოდენობა ტოლია.
#
# გააკეთე 2 კალათა და შეადარე.
# გააკეთე 3 კალათა და შეადარე.
# გააკეთე 4 კალათა და შეადარე.

# class ShoppingCart:
#
#   def __init__(self, items):
#     self.items = items
#
#   def __len__(self):
#     return sum(self.items)
#
#   def __eq__(self, other):
#     if not isinstance(other, ShoppingCart):
#       return False
#     return len(self) == len(other)
#
# c1 = ShoppingCart([2, 3])
# c2 = ShoppingCart([1, 4])
# print("2 კალათა (c1 == c2):", c1 == c2)
#
# c3 = ShoppingCart([3, 2])
# print("3 კალათა (c1 == c2 == c3):", c1 == c2 and c2 == c3)
#
# c4 = ShoppingCart([1, 1, 1])
# print("4 კალათა (c1 == c4):", c1 == c4)

# 3 ამოცანა 3
# გამოიყენე @dataclass მოდული კლასის Book შესაქმნელად:
#
# ველები: title, author, year.
#
# დაამატე მეთოდი is_classic() → აბრუნებს True, თუ წელი < 1970.
#
# შექმენი რამდენიმე წიგნი და შეამოწმე ფუნქცია.

# from dataclasses import dataclass
#
# @dataclass
# class Book:
#   title: str
#   author: str
#   year: int
#
#   def is_classic(self):
#     return self.year < 1970
#
# b1 = Book("ვეფხისტყაოსანი", "შ.რუსთაველი", 1140)
# b2 = Book("ჯაყოს ხიზნები", "მ.ჯავახიშვილი", 1924)
# b3 = Book("ოთარაანთ ქვრივი", "ი.ჭავჭავაძე", 1887)
#
# for book in (b1, b2, b3):
#   print(f"{book.title} ({book.year}) — კლასიკაა? {book.is_classic()}")


#4 ამოცანა 4
# შექმენი კლასი Person, რომელსაც ექნება __del__() მეთოდი, რომელიც ბეჭდავს "Person removed" როცა ობიექტი წაიშლება.
# შექმენი ობიექტი, შემდეგ წაშალე del-ით და ნახე როგორ რეაგირებს garbage collector.

# import gc
#
#
# class Person:
#
#   def __init__(self, name):
#     self.name = name
#
#   def __del__(self):
#     print("Person removed")
#
#
# p = Person("გიორგი")
# print("ობიექტი შეიქმნა:", p.name)
#
# del p
# gc.collect()
#
# print("პროგრამის დასრულება")

# #5 ამოცანა 5
# შექმენი კლასი FunnyCalculator, რომელსაც ექნება:
#
# __add__() – აბრუნებს "Why are you adding numbers? Just buy a calculator".
#
# __mul__() – აბრუნებს "Multiplication is too mainstream...".
#
# __truediv__() – თუ გაყოფ 0-ზე, ბეჭდავს "ZeroDivisionError? Nah, let’s just say infinity"
#
# __str__() – "I’m the funniest calculator in Python!".
#
# ცადე calc + 5, calc * 2, 10 / calc და ნახე რა მოხდება.

# class FunnyCalculator:
#   def __add__(self, other):
#     return "Why are you adding numbers? Just buy a calculator"
#
#   def __mul__(self, other):
#     return "Multiplication is too mainstream..."
#
#   def __truediv__(self, other):
#     if other == 0:
#       print("ZeroDivisionError? Nah, let’s just say infinity")
#       return float("inf")
#     return f"Divided by {other}, still funny!"
#
#   def __str__(self):
#     return "I’m the funniest calculator in Python!"
#
#
# calc = FunnyCalculator()
#
# print(calc)
# print(calc + 5)
# print(calc * 2)
# print(calc / 0)







