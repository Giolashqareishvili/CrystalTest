# def char_generator(text):
#   for ch in text:
#     yield ch
#
#
# word = "CODE"
# gen = char_generator(word)
#
# for char in gen:
#   print(char)


#2
# sia = [1, 2, 3, 4, 5, 6, 7, 8, 9]
#
# while True:
#   raw = input(f"შეიყვანე ინდექსი (0-{len(sia) - 1}): ").strip()
#
#   if not raw.isdigit():
#     print("შეიყვანე მხოლოდ ციფრები!")
#     continue
#
#   idx = int(raw)
#
#   try:
#     value = sia[idx]
#     print(f"ინდექსზე [{idx}] დგას ელემენტი: {value}")
#     break
#   except IndexError:
#     print(f"ინდექსი {idx} სიის საზღვრებს გადაცდა! დასაშვებია 0-დან {len(sia) - 1}-მდე.")

#3
#დეკორატორი ვერ დავასრულე


#4
# import logging
# import random
#
# logging.basicConfig(
#     filename="game.log",
#     level=logging.INFO,
#     encoding="utf-8",
#     format="%(asctime)s | %(message)s",
# )
#
# choices = ("ქვა", "ბადე", "მაკრატელი")
# wins = {
#     "ქვა": "მაკრატელი",
#     "ბადე": "ქვა",
#     "მაკრატელი": "ბადე",
# }
#
# user_score = 0
# comp_score = 0
# round_num = 0
# target = 3
#
# logging.info("=== ახალი თამაში დაიწყო (3 გამარჯვებამდე) ===")
#
# while user_score < target and comp_score < target:
#   user_choice = input("აირჩიე (ქვა / ბადე / მაკრატელი): ").strip()
#
#   if user_choice not in choices:
#     print("არასწორი არჩევანი! სცადე: ქვა, ბადე ან მაკრატელი.")
#     continue
#
#   comp_choice = random.choice(choices)
#   round_num += 1
#
#   if user_choice == comp_choice:
#     result_text = "ფრე"
#     print(f"კომპიუტერმა აირჩია: {comp_choice} — ფრე!")
#   elif wins[user_choice] == comp_choice:
#     user_score += 1
#     result_text = "მოიგო მომხმარებელმა"
#     print(f"კომპიუტერმა აირჩია: {comp_choice} — ეს ხელი შენ მოიგე!")
#   else:
#     comp_score += 1
#     result_text = "მოიგო კომპიუტერმა"
#     print(f"კომპიუტერმა აირჩია: {comp_choice} — ეს ხელი კომპიუტერმა მოიგო!")
#
#   print(f"ანგარიში — შენ: {user_score} | კომპიუტერი: {comp_score}\n")
#
#   logging.info(
#       f"ხელი #{round_num} | შენ: {user_choice} | კომპიუტერი: {comp_choice} | "
#       f"შედეგი: {result_text} | ანგარიში: {user_score}-{comp_score}"
#   )
#
# if user_score == target:
#   winner = "მომხმარებელმა"
# else:
#   winner = "კომპიუტერმა"
#
# print(f"{winner} გაიმარჯვა!")
# logging.info(f"თამაში დასრულდა: {winner} გაიმარჯვა ({user_score}-{comp_score})")

#5
# import random
#
# while True:
#   g1 = random.randint(1, 6)
#   g2 = random.randint(1, 6)
#   print(f"Gamer 1-მა გააგორა: {g1} | Gamer 2-მა გააგორა: {g2}")
#
#   if g1 == g2:
#     print("ფრეა! თავიდან ვაგორებთ...\n")
#     continue
#
#   if g1 > g2:
#     winner, loser = "Gamer 1", "Gamer 2"
#   else:
#     winner, loser = "Gamer 2", "Gamer 1"
#
#   print(f"ამ გაგორებაზე მოიგო: {winner} (წააგო: {loser})")
#
#   answer = (
#       input(f"{winner}, მისცემ კიდევ 1 შანსს {loser}-ს და გავაგოროთ თავიდან? (კი/არა): ")
#       .strip()
#       .lower()
#   )
#
#   if answer not in ("კი", "ki", "yes", "y"):
#     print("თამაში დასრულდა!")
#     break
#
#   print("კარგი, ვაგრძელებთ!\n")
