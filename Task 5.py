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
# def get_year():
#   while True:
#     val = input("შეიყვანე წელი: ").strip()
#     if val.isdigit() and int(val) > 0:
#       return int(val)
#     elif val.isalpha():
#       print("შენ შემოიტანე ასოები, არასწორია! შეიყვანე მხოლოდ წელი (რიცხვი).")
#     else:
#       print("არასწორია! შეიყვანე დადებითი მთელი წელი (მაგ., 2024 ან 2026).")
#
#
# def is_leap_year(year):
#   return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
#
#
# year = get_year()
# if is_leap_year(year):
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