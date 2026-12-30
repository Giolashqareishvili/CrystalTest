from abc import ABC, abstractmethod
from datetime import date, datetime, timedelta
from itertools import chain, count, groupby, islice
import logging
import unicodedata

logging.basicConfig(
    filename="library.log",
    encoding="utf-8",
    errors="replace",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger("library_app")

START_ITEMS = [
    {
        "type": "book",
        "title": "ვეფხისტყაოსანი",
        "year": 1966,
        "author": "რუსთაველი",
        "genre": "პოეზია",
    },
    {
        "type": "book",
        "title": "დიდოსტატის მარჯვენა",
        "year": 1939,
        "author": "გამსახურდია",
        "genre": "რომანი",
    },
    {
        "type": "book",
        "title": "დუნა",
        "year": 1965,
        "author": "ჰერბერტი",
        "genre": "ფანტასტიკა",
    },
    {
        "type": "book",
        "title": "1984",
        "year": 1949,
        "author": "ორუელი",
        "genre": "ფანტასტიკა",
    },
    {
        "type": "book",
        "title": "გალაკტიონის რჩეული",
        "year": 1970,
        "author": "ტაბიძე",
        "genre": "პოეზია",
    },
    {
        "type": "magazine",
        "title": "National Geographic",
        "year": 2026,
        "issue_number": 12,
    },
    {
        "type": "magazine",
        "title": "Time",
        "year": 2025,
        "issue_number": 8,
    },
    {
        "type": "magazine",
        "title": "Wired",
        "year": 2026,
        "issue_number": 4,
    },
]

START_MEMBERS = [
    "ნინო ბერიძე",
    "ლუკა კაპანაძე",
    "მარიამ ლომიძე",
]


def validate_non_empty_text(value: str, field_name: str) -> str:
  if not isinstance(value, str):
    raise ValueError(f"{field_name} უნდა იყოს ტექსტი.")
  normalized = unicodedata.normalize("NFC", value)
  without_invisible = "".join(
      ch for ch in normalized if unicodedata.category(ch) != "Cf"
  )
  cleaned = " ".join(without_invisible.split())
  if not cleaned:
    raise ValueError(f"{field_name} არ შეიძლება იყოს ცარიელი.")
  return cleaned


def validate_positive_int(value: int, field_name: str) -> int:
  if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
    raise ValueError(f"{field_name} უნდა იყოს დადებითი მთელი რიცხვი.")
  return value


class LibraryItem(ABC):

  def __init__(
      self, item_id: int, title: str, year: int, is_available: bool = True
  ) -> None:
    self.item_id = validate_positive_int(item_id, "item_id")
    self.title = validate_non_empty_text(title, "სათაური")
    self.year = year if self.is_valid_year(year) else date.today().year
    self._is_available = bool(is_available)

  @property
  def is_available(self) -> bool:
    return self._is_available

  def set_available(self, state: bool) -> bool:
    self._is_available = bool(state)
    return self._is_available

  @abstractmethod
  def loan_days(self) -> int:
    return 0

  @abstractmethod
  def daily_fine(self) -> float:
    return 0.0

  def __str__(self) -> str:
    status = "ხელმისაწვდომი" if self._is_available else "გატანილი"
    return f"[{self.item_id}] {self.title} ({self.year}) - {status}"

  def __eq__(self, other: object) -> bool:
    if not isinstance(other, LibraryItem):
      return False
    return self.item_id == other.item_id

  @staticmethod
  def is_valid_year(year: int) -> bool:
    return (
        not isinstance(year, bool)
        and isinstance(year, int)
        and 1450 <= year <= date.today().year
    )

  @classmethod
  def from_dict(
      cls, data: dict, item_id: int | None = None
  ) -> "LibraryItem | None":
    try:
      resolved_id = (
          item_id if item_id is not None else int(data.get("item_id", 0))
      )
      valid_id = validate_positive_int(resolved_id, "item_id")
      title = validate_non_empty_text(str(data["title"]), "სათაური")
      year = int(data["year"])
      kind = str(data.get("type", "book")).strip().lower()
      if kind == "magazine":
        issue_number = validate_positive_int(
            int(data["issue_number"]), "issue_number"
        )
        return Magazine(valid_id, title, year, issue_number)
      author = validate_non_empty_text(str(data["author"]), "ავტორი")
      genre = validate_non_empty_text(str(data["genre"]), "ჟანრი")
      return Book(valid_id, title, year, author, genre)
    except (KeyError, TypeError, ValueError) as exc:
      logger.warning("არასწორი START_ITEMS ჩანაწერი: %s", exc)
      return None


class Book(LibraryItem):

  def __init__(
      self, item_id: int, title: str, year: int, author: str, genre: str
  ) -> None:
    super().__init__(item_id, title, year)
    self.author = validate_non_empty_text(author, "ავტორი")
    self.genre = validate_non_empty_text(genre, "ჟანრი")

  def loan_days(self) -> int:
    return 14

  def daily_fine(self) -> float:
    return 0.5

  def __str__(self) -> str:
    return f"{super().__str__()} | წიგნი: {self.author} ({self.genre})"


class Magazine(LibraryItem):

  def __init__(
      self, item_id: int, title: str, year: int, issue_number: int
  ) -> None:
    super().__init__(item_id, title, year)
    self.issue_number = validate_positive_int(issue_number, "issue_number")

  def loan_days(self) -> int:
    return 7

  def daily_fine(self) -> float:
    return 1.0

  def __str__(self) -> str:
    return f"{super().__str__()} | ჟურნალი №{self.issue_number}"


class Member:

  def __init__(self, member_id: int, name: str) -> None:
    self.member_id = validate_positive_int(member_id, "member_id")
    self.name = validate_non_empty_text(name, "სახელი")
    self.__borrowed: list[int] = []
    self.__fines: float = 0.0

  @property
  def fines(self) -> float:
    return round(self.__fines, 2)

  def can_borrow(self) -> bool:
    return len(self.__borrowed) < 3 and self.__fines < 10.0

  def add_fine(self, amount: float) -> float:
    if amount > 0:
      self.__fines += amount
    return self.fines

  def add_borrowed(self, item_id: int) -> int:
    validate_positive_int(item_id, "item_id")
    if item_id not in self.__borrowed:
      self.__borrowed.append(item_id)
    return len(self.__borrowed)

  def remove_borrowed(self, item_id: int) -> int:
    if item_id in self.__borrowed:
      self.__borrowed.remove(item_id)
    return len(self.__borrowed)

  def __len__(self) -> int:
    return len(self.__borrowed)

  def __str__(self) -> str:
    return (
        f"[{self.member_id}] {self.name} | გატანილი: {len(self)} | "
        f"ჯარიმა: {self.fines:.2f} ₾"
    )


class Loan:

  def __init__(
      self, item: LibraryItem, member: Member, start_date: date
  ) -> None:
    if not isinstance(start_date, date):
      raise TypeError("start_date უნდა იყოს date ობიექტი.")
    self.item = item
    self.member = member
    self.start_date = start_date
    self.due_date = start_date + timedelta(days=item.loan_days())
    self.returned = False

  def is_overdue(self, today: date) -> bool:
    return (today - self.due_date).days > 0

  def calculate_fine(self, today: date) -> float:
    days = (today - self.due_date).days
    if days <= 0:
      return 0.0
    return round(days * self.item.daily_fine(), 2)


class Library:

  def __init__(self) -> None:
    self.items: list[LibraryItem] = []
    self.members: dict[int, Member] = {}
    self.loans: list[Loan] = []
    self._next_item_id = count(1)
    self._next_member_id = count(1)

  def add_item(self, item: LibraryItem | None) -> LibraryItem | None:
    if item is None:
      return None
    if item not in self.items:
      self.items.append(item)
    return item

  def add_member(self, name: str) -> Member | None:
    try:
      cleaned = validate_non_empty_text(name, "წევრის სახელი")
    except ValueError as exc:
      logger.warning("წევრის დამატება ვერ შესრულდა: %s", exc)
      return None
    member_id = next(self._next_member_id)
    member = Member(member_id, cleaned)
    self.members[member_id] = member
    logger.info("ახალი წევრი დაემატა: [%s] %s", member_id, cleaned)
    return member

  def find_by_title(self, text: str) -> list[LibraryItem]:
    query = (
        validate_non_empty_text(text, "სათაური").lower() if text.strip() else ""
    )
    if not query:
      return []
    return [item for item in self.items if query in item.title.lower()]

  def _find_item(self, item_id: int) -> LibraryItem | None:
    for item in self.items:
      if item.item_id == item_id:
        return item
    return None

  def borrow(
      self, member_id: int, item_id: int, borrow_date: date
  ) -> tuple[bool, str]:
    member = self.members.get(member_id)
    item = self._find_item(item_id)
    if not member and not item:
      logger.warning(
          "გატანაზე უარი: წევრი=%s და მასალა=%s ვერ მოიძებნა",
          member_id,
          item_id,
      )
      return False, "წევრი და მასალა ვერ მოიძებნა."
    if not member:
      logger.warning("გატანაზე უარი: წევრი=%s ვერ მოიძებნა", member_id)
      return False, f"წევრი ID={member_id} ვერ მოიძებნა."
    if not item:
      logger.warning("გატანაზე უარი: მასალა=%s ვერ მოიძებნა", item_id)
      return False, f"მასალა ID={item_id} ვერ მოიძებნა."
    if not item.is_available:
      logger.warning("მასალა უკვე გატანილია: ID=%s", item_id)
      return False, "მასალა ხელმისაწვდომი არ არის."
    if not member.can_borrow():
      logger.warning("წევრს უარი ეთქვა გატანაზე: %s", member.name)
      return False, "წევრმა ამოწურა ლიმიტი ან აქვს ჯარიმა >= 10 ₾."

    item.set_available(False)
    member.add_borrowed(item.item_id)
    loan = Loan(item, member, borrow_date)
    self.loans.append(loan)
    logger.info(
        "გატანა: %s -> %s (ვადა: %s)",
        member.name,
        item.title,
        loan.due_date.strftime("%d.%m.%Y"),
    )
    return True, f"გაიცა. ვადა: {loan.due_date.strftime('%d.%m.%Y')}"

  def return_item(self, item_id: int, return_date: date) -> tuple[bool, float]:
    for loan in reversed(self.loans):
      if loan.item.item_id == item_id and not loan.returned:
        if return_date < loan.start_date:
          logger.warning(
              "დაბრუნების თარიღი გატანაზე ადრეა: ID=%s (%s < %s)",
              item_id,
              return_date,
              loan.start_date,
          )
          return False, 0.0
        loan.returned = True
        loan.item.set_available(True)
        loan.member.remove_borrowed(item_id)
        fine = loan.calculate_fine(return_date)
        if fine > 0:
          loan.member.add_fine(fine)
          logger.warning(
              "ვადაგადაცილებული დაბრუნება: %s (%s), ჯარიმა: %.2f ₾",
              loan.member.name,
              loan.item.title,
              fine,
          )
        else:
          logger.info("დაბრუნება: %s (%s)", loan.member.name, loan.item.title)
        return True, fine
    return False, 0.0

  def overdue_loans(self, today: date) -> list[Loan]:
    return [
        loan
        for loan in self.loans
        if not loan.returned and loan.is_overdue(today)
    ]

  def statistics(self) -> dict:
    available = [item for item in self.items if item.is_available]
    books = [item for item in self.items if isinstance(item, Book)]
    magazines = [item for item in self.items if isinstance(item, Magazine)]

    genres = {book.genre for book in books}
    books_sorted = sorted(books, key=lambda b: b.genre)
    by_genre = {
        genre: sum(1 for _ in group)
        for genre, group in groupby(books_sorted, key=lambda b: b.genre)
    }

    fined_member_ids = {
        m.member_id for m in self.members.values() if m.fines > 0
    }
    total_fines = round(sum(m.fines for m in self.members.values()), 2)
    preview = list(islice(chain(books, magazines), 3))

    return {
        "total_items": len(self.items),
        "available_items": len(available),
        "genres": genres,
        "books_by_genre": by_genre,
        "fined_member_ids": fined_member_ids,
        "total_fines": total_fines,
        "preview_count": len(preview),
    }


def read_int(prompt: str, positive_only: bool = True) -> int | None:
  try:
    value = int(input(prompt).strip())
    if positive_only and value <= 0:
      logger.warning("არადადებითი ID-ის შეყვანა: %s", value)
      return None
    return value
  except ValueError:
    logger.warning("არასწორი მთელი რიცხვის შეყვანა.")
    return None


def read_date(prompt: str, allow_empty: bool = True) -> date | None:
  raw = input(prompt).strip()
  if allow_empty and not raw:
    return date.today()
  for fmt in ("%d-%m-%Y", "%Y-%m-%d", "%d.%m.%Y"):
    try:
      return datetime.strptime(raw, fmt).date()
    except ValueError:
      continue
  logger.warning("არასწორი თარიღის ფორმატი: %s", raw)
  return None


def seed_library() -> Library:
  lib = Library()
  for raw in START_ITEMS:
    item_id = next(lib._next_item_id)
    lib.add_item(LibraryItem.from_dict(raw, item_id=item_id))
  for member_name in START_MEMBERS:
    lib.add_member(member_name)
  return lib


def print_menu() -> str:
  print("\n===== ბიბლიოთეკა =====")
  print("1. ყველა მასალის ნახვა")
  print("2. ძებნა სათაურით")
  print("3. ახალი წევრის დამატება")
  print("4. მასალის გატანა")
  print("5. მასალის დაბრუნება")
  print("6. ვადაგადაცილებულები")
  print("7. სტატისტიკა")
  print("0. გასვლა")
  return input("აირჩიე: ").strip()


def handle_borrow(lib: Library) -> bool:
  member_id = read_int("წევრის ID: ")
  item_id = read_int("მასალის ID: ")
  dt = read_date("თარიღი (dd-mm-yyyy / yyyy-mm-dd, ცარიელი=დღეს): ")
  if member_id is None or item_id is None or dt is None:
    print("არასწორი რიცხვი ან თარიღი.")
    return False
  ok, msg = lib.borrow(member_id, item_id, dt)
  print(msg)
  return ok


def handle_return(lib: Library) -> bool:
  item_id = read_int("მასალის ID: ")
  dt = read_date("თარიღი (dd-mm-yyyy / yyyy-mm-dd, ცარიელი=დღეს): ")
  if item_id is None or dt is None:
    print("არასწორი რიცხვი ან თარიღი.")
    return False
  ok, fine = lib.return_item(item_id, dt)
  print(
      f"დაბრუნდა. ჯარიმა: {fine:.2f} ₾"
      if ok
      else "აქტიური გატანა ვერ მოიძებნა ან თარიღი არასწორია."
  )
  return ok


def handle_overdue(lib: Library) -> int:
  dt = read_date(
      "შემოწმების თარიღი (dd-mm-yyyy / yyyy-mm-dd): ", allow_empty=False
  )
  if dt is None:
    print("არასწორი თარიღის ფორმატი.")
    return 0
  loans = lib.overdue_loans(dt)
  for loan in loans:
    print(
        f"{loan.member.name} | {loan.item.title} | "
        f"ვადა: {loan.due_date.strftime('%d.%m.%Y')} | "
        f"ჯარიმა: {loan.calculate_fine(dt):.2f} ₾"
    )
  return len(loans)


def handle_statistics(lib: Library) -> dict:
  stats = lib.statistics()
  print("--- სტატისტიკა ---")
  print(
      f"სულ მასალა: {stats['total_items']} (ხელმისაწვდომი:"
      f" {stats['available_items']})"
  )
  print(f"უნიკალური ჟანრები: {stats['genres']}")
  print("წიგნები ჟანრების მიხედვით:")
  for genre, cnt in stats["books_by_genre"].items():
    print(f"  {genre}: {cnt}")
  print(f"ჯარიმიანი წევრები: {len(stats['fined_member_ids'])}")
  print(f"ჯამური ჯარიმა: {stats['total_fines']} ₾")
  return stats


def run_app() -> int:
  lib = seed_library()
  while True:
    choice = print_menu()
    if choice == "0":
      print("ნახვამდის!")
      break
    if choice == "1":
      for item in lib.items:
        print(item)
    elif choice == "2":
      matches = lib.find_by_title(input("სათაური: "))
      for item in matches:
        print(item)
      if not matches:
        print("ვერ მოიძებნა.")
    elif choice == "3":
      raw_name = input("წევრის სახელი: ")
      member = lib.add_member(raw_name)
      if member:
        print("დაემატა:", member)
      else:
        print(f"სახელი არასწორია (მიღებული: {raw_name!r}).")
    elif choice == "4":
      handle_borrow(lib)
    elif choice == "5":
      handle_return(lib)
    elif choice == "6":
      handle_overdue(lib)
    elif choice == "7":
      handle_statistics(lib)
    else:
      print("არასწორი არჩევანი.")
  return 0


if __name__ == "__main__":
  try:
    run_app()
  except KeyboardInterrupt:
    print("\nპროგრამა შეწყდა.")