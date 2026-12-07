
class Driver:
    def __init__(self, name, number):
        self.name = name
        self.number = number
        self.points = 0

    def update_points(self, points):
        if points >= 0:
            self.points += points
        else:
            print("Points cannot be negative.")


class Component:
    def __init__(self, name, condition):
        self.name = name
        self.condition = condition

    def check_condition(self):
        return self.condition == "Good"

    def replace(self):
        self.condition = "Good"
        print(self.name, "has been replaced.")


class Car:
    def __init__(self, model):
        self.model = model
        self.components = []

    def add_component(self, component):
        for item in self.components:
            if item.name == component.name:
                print("Component already exists.")
                return

        self.components.append(component)
        print(component.name, "added to", self.model)

    def check_car(self):
        if len(self.components) == 0:
            print("No components installed.")
            return

        for component in self.components:
            if not component.check_condition():
                print("Car is not ready. Check:", component.name)
                return

        print("Car is ready to race!")


class F1Team:
    def __init__(self, name):
        self.name = name
        self.drivers = []
        self.cars = []

    def add_driver(self, driver):
        if len(self.drivers) >= 2:
            print("Team already has two drivers.")
            return

        for item in self.drivers:
            if item.number == driver.number:
                print("Driver number already exists.")
                return

        self.drivers.append(driver)
        print(driver.name, "joined", self.name)

    def add_car(self, car):
        if len(self.cars) >= 2:
            print("Team already has two cars.")
            return

        self.cars.append(car)
        print(car.model, "added to", self.name)

    def show_team(self):
        print("\nTeam:", self.name)

        print("\nDrivers:")
        for driver in self.drivers:
            print(driver.name, "- Number:", driver.number,
                  "- Points:", driver.points)

        print("\nCars:")
        for car in self.cars:
            print(car.model)


team = F1Team("Mercedes")

driver1 = Driver("Lewis Hamilton", 44)
driver2 = Driver("George Russell", 63)

team.add_driver(driver1)
team.add_driver(driver2)

car1 = Car("Mercedes W16")
car2 = Car("Mercedes W16")

team.add_car(car1)
team.add_car(car2)

engine = Component("Engine", "Good")
brakes = Component("Brakes", "Good")
tyres = Component("Tyres", "Damaged")

car1.add_component(engine)
car1.add_component(brakes)
car1.add_component(tyres)

car1.check_car()

tyres.replace()

car1.check_car()

driver1.update_points(25)
driver2.update_points(18)

team.show_team()
