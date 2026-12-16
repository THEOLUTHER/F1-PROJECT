from src.models.driver import Driver
from src.models.car import Car


class F1Team:

    def __init__(self, name):
        if not name:
            raise ValueError("Team name cannot be empty.")

        self.name = name
        self.drivers = []
        self.cars = []

    def add_driver(self, driver):
        if not isinstance(driver, Driver):
            raise TypeError("Only Driver objects can be added.")

        if len(self.drivers) >= 2:
            raise ValueError("A team can only have two drivers.")

        for item in self.drivers:
            if item.number == driver.number:
                raise ValueError("Driver number already exists.")

        self.drivers.append(driver)

    def add_car(self, car):
        if not isinstance(car, Car):
            raise TypeError("Only Car objects can be added.")

        if len(self.cars) >= 2:
            raise ValueError("A team can only have two cars.")

        self.cars.append(car)

    def show_team(self):
        return {
            "name": self.name,
            "drivers": self.drivers,
            "cars": self.cars
        }
