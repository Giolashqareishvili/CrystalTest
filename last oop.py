#1

# from abc import ABC, abstractmethod
#
# class Earth(ABC):
#
#   def __init__(self, name, temperature_c):
#     self.name = name
#     self.__temperature_c = temperature_c
#
#   @property
#   def temperature_c(self):
#     return self.__temperature_c
#
#   @abstractmethod
#   def describe_ecosystem(self):
#     pass
#
# class Ocean(Earth):
#
#   def __init__(self, name, temperature_c, depth_m):
#     super().__init__(name, temperature_c)
#     self.depth_m = depth_m
#
#   def describe_ecosystem(self):
#     return f"ოკეანე '{self.name}': სიღრმე {self.depth_m} მ, ტემპერატურა {self.temperature_c}°C"
#
# class Forest(Earth):
#
#   def __init__(self, name, temperature_c, tree_species):
#     super().__init__(name, temperature_c)
#     self.tree_species = tree_species
#
#   def describe_ecosystem(self):
#     return f"ტყე '{self.name}': {self.tree_species} სახეობა, ტემპერატურა {self.temperature_c}°C"
#
# class Mountain(Earth):
#
#   def __init__(self, name, temperature_c, height_m):
#     super().__init__(name, temperature_c)
#     self.height_m = height_m
#
#   def describe_ecosystem(self):
#     return f"მთა '{self.name}': სიმაღლე {self.height_m} მ, ტემპერატურა {self.temperature_c}°C"
#
#
# class ProtectedAreaMixin:
#
#   def protection_status(self):
#     return f"'{self.name}' დაცული ტერიტორიაა"
#
# class NationalPark(Forest, ProtectedAreaMixin):
#
#   def __init__(self, name, temperature_c, tree_species, park_code):
#     super().__init__(name, temperature_c, tree_species)
#     self.park_code = park_code
#
# zones = [
#     Ocean("წყნარი ოკეანე", 18, 10100),
#     Forest("ბორჯომის ტყე", 14, 45),
#     Mountain("კავკასიონი", 4, 5068),
#     NationalPark("ლაგოდეხი", 15, 60, "LG-01"),
# ]
#
# for zone in zones:
#   print(zone.describe_ecosystem())
#
# park = zones[-1]
# print(park.protection_status())
# print(NationalPark.__mro__)

#2

# RAW_RECIPES = {
#     ("წყალი", "ვაშლი"): "ვაშლის წვენი",
#     ("ღამურა", "ბუმბული"): "კოვიდის ელექსირი",
#     ("ყვავილი", "წყალი"): "ყვავილოვანი ჩაი",
#     ("ვაშლი", "ყვავილი"): "არომატული კომპოტი",
#     ("წყალი", "ბუმბული"): "აჯაფსანდალი",
#     ("ღამურა", "ვაშლი"): "ჩინური დელეკატესი",
#     ("ყვავილი", "ღამურა"): "ღამის სურნელი",
#     ("ბუმბული", "ყვავილი"): "ჰაეროვანი ნექტარი",
#     ("წყალი", "ღამურა"): "სიკვდილის გემო",
#     ("ვაშლი", "ბუმბული"): "ხრაშუნა ბუმბული",
# }
#
# # ავტომატურად ვაწესრიგებთ ყველა გასაღებს ანბანურად
# RECIPES = {tuple(sorted(pair)): result for pair, result in RAW_RECIPES.items()}
#
#
# def brew(a, b):
#   if a == b:
#     return "2 ერთნაირს ვერ მოხარშავ"
#   return RECIPES.get(tuple(sorted((a, b))), "უცნობი კომბინაცია")


# print(brew("ღამურა", "ბუმბული"))
# print(brew("ბუმბული", "ღამურა"))


#3
# from abc import ABC, abstractmethod
#
#
# class Transport(ABC):
#
#   def __init__(self, fuel, speed, capacity):
#     self.__fuel = max(0, float(fuel))
#     self.speed = speed
#     self.capacity = capacity
#
#   @property
#   def fuel(self):
#     return self.__fuel
#
#   def _consume_fuel(self, amount):
#     if amount < 0:
#       return
#     self.__fuel = max(0.0, self.__fuel - amount)
#
#   @abstractmethod
#   def move(self, distance_km):
#     pass
#
#
# class Car(Transport):
#
#   def move(self, distance_km):
#     needed = distance_km * 0.07
#     if self.fuel < needed:
#       return f"მანქანა: საწვავი არ ჰყოფნის ({self.fuel:.1f} ლ დარჩა)"
#     self._consume_fuel(needed)
#     return f"მანქანა ({self.speed} კმ/სთ, {self.capacity} ადგილი): გაიარა {distance_km} კმ, დარჩა {self.fuel:.1f} ლ"
#
#
# class Bus(Transport):
#
#   def move(self, distance_km):
#     needed = distance_km * (0.15 + self.capacity * 0.002)
#     if self.fuel < needed:
#       return f"ავტობუსი: საწვავი არ ჰყოფნის ({self.fuel:.1f} ლ დარჩა)"
#     self._consume_fuel(needed)
#     return f"ავტობუსი ({self.speed} კმ/სთ, {self.capacity} ადგილი): გაიარა {distance_km} კმ, დარჩა {self.fuel:.1f} ლ"
#
#
# class Bike(Transport):
#
#   def __init__(self, speed, capacity=1):
#     super().__init__(fuel=0, speed=speed, capacity=capacity)
#
#   def move(self, distance_km):
#     return f"ველოსიპედი ({self.speed} კმ/სთ, {self.capacity} ადგილი): გაიარა {distance_km} კმ (საწვავი: {self.fuel:.1f})"
#
#
# def run_trip(vehicles, distance_km):
#   for v in vehicles:
#     print(v.move(distance_km))
#
#
# fleet = [
#     Car(fuel=50, speed=120, capacity=5),
#     Bus(fuel=120, speed=70, capacity=45),
#     Bike(speed=25, capacity=1),
# ]
#
# run_trip(fleet, 100)
