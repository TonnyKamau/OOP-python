# Base Class
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery = battery  # in mAh

    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def charge(self, amount):
        self.battery += amount
        print(f"{self.brand} {self.model} charged! Battery is now {self.battery}mAh")

    def info(self):
        print(f"Smartphone: {self.brand} {self.model}, Storage: {self.storage}GB, Battery: {self.battery}mAh")


# Child Class (Inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system  # extra attribute for gaming phones

    # Polymorphism: overriding info() method
    def info(self):
        print(f"Gaming Phone: {self.brand} {self.model}, Storage: {self.storage}GB, Battery: {self.battery}mAh, Cooling: {self.cooling_system}")

    def play_game(self, game):
        print(f"{self.brand} {self.model} is playing {game} with {self.cooling_system} cooling system!")


# Testing
phone1 = Smartphone("Samsung", "Galaxy S24", 256, 4000)
phone1.info()
phone1.make_call("0798428931")
phone1.charge(500)

print("\n---\n")

gaming_phone = GamingPhone("Asus", "ROG 7", 512, 6000, "Liquid Cooling")
gaming_phone.info()
gaming_phone.play_game("PUBG Mobile")
