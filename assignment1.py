# Assignment 1: Design Your Own Class

class Smartphone:
    def __init__(self, brand, model, battery):
        self.brand = brand
        self.model = model
        self.__battery = battery  # private variable (encapsulation)

    def make_call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")

    def get_battery(self):
        return f"Battery level: {self.__battery}%"


class SmartphoneWithCamera(Smartphone):  # Inheritance
    def __init__(self, brand, model, battery, camera_megapixels):
        super().__init__(brand, model, battery)
        self.camera_megapixels = camera_megapixels

    def take_photo(self):
        print(f"📸 Taking a {self.camera_megapixels}MP photo with {self.brand} {self.model}!")


# ---- Test ----
phone1 = Smartphone("Samsung", "S23", 85)
phone2 = SmartphoneWithCamera("iPhone", "14 Pro", 95, 48)

phone1.make_call("08012345678")
print(phone1.get_battery())

phone2.make_call("09098765432")
phone2.take_photo()
print(phone2.get_battery())
