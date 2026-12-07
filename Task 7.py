# import pandas as pd
#
# books_data = {
#     "title": [
#         "ვეფხისტყაოსანი",
#         "დიუნი",
#         "შერლოკ ჰოლმსი",
#         "დათა თუთაშხია",
#         "1984",
#         "სამოსელი პირველი",
#     ],
#     "genre": [
#         "ისტორიული",
#         "ფანტასტიკა",
#         "დეტექტივი",
#         "ისტორიული",
#         "ფანტასტიკა",
#         "ისტორიული",
#     ],
#     "price": [35.0, 28.5, 22.0, 30.0, 19.5, 32.0],
#     "stock": [12, 8, 15, 10, 20, 7],
# }
#
#
# df = pd.DataFrame(books_data)
# print("წიგნების კატალოგი:")
# print(df)
#
#
# df.to_excel("books.xlsx", index=False)
# df.to_csv("books.csv", index=False, encoding="utf-8-sig")
#
# df_csv = pd.read_csv("books.csv")
# print("\nცხრილის ზომა (სტრიქონი, სვეტი):", df_csv.shape)
# print("საშუალო ფასი:", round(df_csv["price"].mean(), 2))

#2 დავალება
# import pandas as pd
#
# df = pd.read_excel("books.xlsx")
# df["discount_price"] = (df["price"] * 0.85).round(2)
# df["total_value"] = (df["discount_price"] * df["stock"]).round(2)
# df = df.sort_values(by="total_value", ascending=False)
# print(df)
#
# df.to_excel("books_discounted.xlsx", index=False)

#3 დავალება

# import pandas as pd
# df = pd.read_excel("books_discounted.xlsx")
# fantasy_in_stock = df[(df["genre"] == "ფანტასტიკა") & (df["stock"] > 10)]
# fantasy_in_stock.to_csv("fantasy_in_stock.csv", index=False, encoding="utf-8-sig")
# cheap_or_detective = df[
#     (df["discount_price"] < 15) | (df["genre"] == "დეტექტივი")
# ]
# print("ფასდაკლებით < 15 ლარი ან დეტექტივი:")
# print(cheap_or_detective)

#4 დავალება

# from pathlib import Path
# import pandas as pd
# branches_dir = Path("branches")
# branches_dir.mkdir(exist_ok=True)
# branch_sales = {
#     "tbilisi": [1200, 1500, 1100, 1750],
#     "batumi": [950, 1300, 1450, 1200],
#     "kutaisi": [800, 900, 1050, 950],
# }
#
# for name, revenues in branch_sales.items():
#   df_branch = pd.DataFrame({"revenue": revenues})
#   df_branch.to_excel(branches_dir / f"{name}.xlsx", index=False)
#
# dfs = []
# for file in branches_dir.glob("*.xlsx"):
#   df_temp = pd.read_excel(file)
#   df_temp["branch"] = file.stem  # მაგ. "tbilisi.xlsx" -> "tbilisi"
#   dfs.append(df_temp)
#
# all_sales = pd.concat(dfs, ignore_index=True)
# print("გაერთიანებული ცხრილი:")
# print(all_sales)
# summary = all_sales.groupby("branch")["revenue"].agg(["count", "sum", "mean"])
# print("\nშეჯამება ფილიალების მიხედვით:")
# print(summary)

#5
# from openpyxl import load_workbook
# import pandas as pd
#
#
# raw_orders = pd.DataFrame({
#     "customer": [" გიორგი", "მარიამი ", "მარიამი ", "დავითი", None, "თამარი"],
#     "city": ["თბილისი", "რუსთავი", "რუსთავი", None, "გორი", "თბილისი"],
#     "amount": ["250", "140", "140", "არასწორი", "90", "310"],
# })
# raw_orders.to_csv("dirty_orders.csv", index=False, encoding="utf-8-sig")
#
# df = pd.read_csv("dirty_orders.csv")
#
# df["customer"] = df["customer"].str.strip()
# df = df.dropna(subset=["customer"]).drop_duplicates()
# df["city"] = df["city"].fillna("მიუთითებელი")
# df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
# df = df.reset_index(drop=True)
# df.to_excel("clean_orders.xlsx", index=False)
#
# wb = load_workbook("clean_orders.xlsx")
# ws = wb.active
# first_data_row = 2
# last_data_row = len(df) + 1
# total_row = last_data_row + 1
#
# ws.cell(row=total_row, column=1, value="სულ ჯამი")
# ws.cell(row=total_row, column=3, value=f"=SUM(C{first_data_row}:C{last_data_row})")
#
# wb.save("clean_orders.xlsx")
# print("მზადაა!")
