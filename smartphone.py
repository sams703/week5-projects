# Base class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"

# Smartphone inherits from Device
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # call parent constructor
        self.storage = storage
        self.__battery = battery  # encapsulated (private attribute)

    def make_call(self, number):
        print(f"📞 Calling {number} from {self.device_info()}")

    def take_photo(self):
        print(f"📸 Taking a photo with {self.device_info()}")

    def get_battery(self):   # encapsulation (getter)
        return f"🔋 Battery level: {self.__battery}%"

    def charge(self, amount):
        self.__battery = min(100, self.__battery + amount)
        print(f"⚡ Charging... Battery is now {self.__battery}%")

# Example usage
phone1 = Smartphone("Samsung", "Galaxy S22", "128GB", 80)
phone2 = Smartphone("Apple", "iPhone 13", "256GB", 50)

phone1.make_call("0712345678")
phone1.take_photo()
print(phone1.get_battery())
phone1.charge(15)

print(phone2.device_info(), phone2.storage)
