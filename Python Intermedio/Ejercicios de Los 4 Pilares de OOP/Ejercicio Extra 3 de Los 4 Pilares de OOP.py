class Vehicle:
    def __init__(self, _brand, _year):
        self._brand = _brand
        self._year = _year 

    def get_info(self):
        return (f"{self._brand}-{self._year}")

class Car(Vehicle):
    def __init__(self, _brand, _year, _doors):
        super().__init__(_brand, _year)
        self._doors = _doors
            
    def get_info(self):
        return (f"{self._brand} ({self._year}) - {self._doors} puertas")

class Motorcycle(Vehicle):
    def __init__(self, _brand, _year, _type):
        super().__init__(_brand, _year)
        self._type = _type


    def get_info(self):
        return (f"{self._brand} ({self._year}) - Tipo: {self._type}")

vehicle1 = Car("Toyota",2026,4)
print(vehicle1.get_info())
motorcycle1 = Motorcycle("Honda",2011,"enduro")
print(motorcycle1.get_info())
