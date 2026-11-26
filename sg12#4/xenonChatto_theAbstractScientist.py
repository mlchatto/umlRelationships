from abc import ABC, abstractmethod

class Sensor(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def get_reading(self):
        pass

class PHSensor(Sensor):
    def __init__(self, name = "pH Sensor"):
        super().__init__(name)

    def get_reading(self):
        print(f"[{self.name}] Reading: 7.2 pH (Neutral)")

class TempSensor(Sensor):
    def __init__(self, name = "Temperature Sensor"):
        super().__init__(name)

    def get_reading(self):
        print(f"[{self.name}] Reading: 24.5°C")

ph_sensor = PHSensor()
temp_sensor = TempSensor()

print("\n--- Lab Inventory System ---")
ph_sensor.get_reading()
temp_sensor.get_reading()
print("--------------------------------")