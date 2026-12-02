#1
# from itertools import permutations
#
#
# def show_and_count_permutations(text):
#   variants = ["".join(p) for p in permutations(text)]
#
#   for idx, variant in enumerate(variants, start=1):
#     print(f"{idx}. {variant}")
#
#   return len(variants)
#
#
# word = "ABCD"
# total = show_and_count_permutations(word)
# print(f"სულ ვარიანტების რაოდენობა: {total}")

#2
# from datetime import date, timedelta
#
# today = date.today()
#
# days_to_next_tuesday = 8 - today.weekday()
# next_week_tuesday = today + timedelta(days=days_to_next_tuesday)
#
# print("დღევანდელი თარიღი:", today)
# print("მომდევნო კვირის პირველი სამშაბათი:", next_week_tuesday)

#3   (შვედეთში 1712 წელი იყო 30 თებერვლით :D )
# from datetime import date
#
#
# def is_leap_year_by_feb29(year):
#   try:
#     date(year, 2, 29)
#     return True
#   except ValueError:
#     return False
#
#
# year = int(input("შეიყვანე წელი: "))
#
# if is_leap_year_by_feb29(year):
#   print(f"{year} წელი არის ნაკიანი.")
# else:
#   print(f"{year} წელი არ არის ნაკიანი.")

#4
# from itertools import combinations
#
# numbers = [1, 2, 3, 4, 5]
# comb_list = list(combinations(numbers, 3))
#
# for idx, combo in enumerate(comb_list, start=1):
#   print(f"{idx}. {combo}")
#
# print(f"სულ კომბინაციების რაოდენობა: {len(comb_list)}")

#5
# from itertools import combinations
#
# word = "XYZ"
# all_combinations = []
#
# for length in range(1, len(word) + 1):
#   for combo in combinations(word, length):
#     all_combinations.append("".join(combo))
#
# for idx, item in enumerate(all_combinations, start=1):
#   print(f"{idx}. {item}")

#6 დავალება
# from datetime import date
#
#
# def days_until_birthday(birth_date, today=None):
#   if today is None:
#     today = date.today()
#
#
#   try:
#     next_bday = date(today.year, birth_date.month, birth_date.day)
#   except ValueError:
#     next_bday = date(today.year, 2, 28)
#
#
#   if next_bday < today:
#     try:
#       next_bday = date(today.year + 1, birth_date.month, birth_date.day)
#     except ValueError:
#       next_bday = date(today.year + 1, 2, 28)
#
#   return (next_bday - today).days
#
#
# def get_birthday_from_user():
#   while True:
#     raw = input("შეიყვანე დაბადების თარიღი (YYYY-MM-DD): ").strip()
#     try:
#       year, month, day = map(int, raw.split("-"))
#       bday = date(year, month, day)
#       if bday > date.today():
#         print("დაბადების თარიღი მომავალში ვერ იქნება! სცადე თავიდან.")
#         continue
#       return bday
#     except ValueError:
#       print("არასწორი ფორმატი ან თარიღი! გამოიყენე ფორმატი YYYY-MM-DD (მაგ., 2000-12-10).")
#
#
#
# user_birthday = get_birthday_from_user()
# days_left = days_until_birthday(user_birthday)
#
# if days_left == 0:
#   print("გილოცავ! დაბადების დღე დღეს გაქვს!")
# else:
#   print(f"შემდეგ დაბადების დღემდე დარჩენილია {days_left} დღე.")
#
#
# sample_birthday = date(2000, 12, 10)
# print(
#     f"მაგალითი ({sample_birthday}) — დარჩენილია"
#     f" {days_until_birthday(sample_birthday)} დღე."
# )

# #7
# from itertools import product
# import random
#
# digits = "123456"
#
#
# target_password = "".join(random.choices(digits, k=4))
# print(f"(სატესტოდ — ჩაფიქრებული პაროლი: {target_password})")
#
# attempts = 0
#
#
# for combo in product(digits, repeat=4):
#   attempt = "".join(combo)
#   attempts += 1
#   print(f"ცდა #{attempts}: {attempt}")
#
#   if attempt == target_password:
#     print("პაროლი სწორია, საცავი გახსნილია")
#     break

