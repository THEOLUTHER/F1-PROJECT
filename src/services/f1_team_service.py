
from src.models.f1_team import F1Team
from src.models.driver import Driver
from src.models.car import Car
from src.models.component import Component
from src.database.database import Database


class F1TeamService:

    def __init__(self, team, database, team_id=None):

        if not isinstance(team, F1Team):
            raise TypeError("A valid F1Team object is required.")

        if not isinstance(database, Database):
            raise TypeError("A valid Database object is required.")

        self.team = team
        self.database = database

        if team_id is None:
            self.team_id = self.database.add_team(team.name)
        else:
            self.team_id = team_id

    def load_from_database(self):

        # LOAD DRIVERS
        for item in self.database.get_drivers(self.team_id):
            driver = Driver(item["name"], item["number"])
            driver.update_points(item["points"])
            self.team.add_driver(driver)

        # LOAD CARS
        for item in self.database.get_cars(self.team_id):
            car = Car(item["model"])
            car.database_id = item["id"]

            # LOAD COMPONENTS
            for component_item in self.database.get_components(item["id"]):
                component = Component(
                    component_item["name"],
                    component_item["condition"]
                )

                component.database_id = component_item["id"]
                car.add_component(component)

            self.team.add_car(car)

    # DRIVER MANAGEMENT

    def add_driver(self, name, number):

        driver = Driver(name, number)
        self.team.add_driver(driver)

        self.database.add_driver(
            self.team_id, name, number
        )

        return driver

    def update_driver_points(self, driver, points):

        if driver not in self.team.drivers:
            raise ValueError("Driver does not belong to this team.")

        driver.update_points(points)

        drivers = self.database.get_drivers(self.team_id)

        for item in drivers:
            if item["number"] == driver.number:
                self.database.update_driver_points(
                    item["id"], points
                )
                break

    # CAR MANAGEMENT

    def add_car(self, model):

        car = Car(model)
        self.team.add_car(car)

        car_id = self.database.add_car(
            self.team_id, model
        )

        car.database_id = car_id

        return car

    # COMPONENT MANAGEMENT

    def add_component(self, car, name, condition):

        if car not in self.team.cars:
            raise ValueError("Car does not belong to this team.")

        component = Component(name, condition)
        car.add_component(component)

        component_id = self.database.add_component(
            car.database_id, name, condition
        )

        component.database_id = component_id

        return component

    def replace_component(self, car, component):

        if car not in self.team.cars:
            raise ValueError("Car does not belong to this team.")

        if component not in car.components:
            raise ValueError("Component does not belong to this car.")

        component.replace()

        self.database.update_component_condition(
            component.database_id,
            component.condition
        )

    def check_car(self, car):

        if car not in self.team.cars:
            raise ValueError("Car does not belong to this team.")

        return car.check_car()

    # DATABASE RETRIEVAL

    def get_team(self):
        return self.team.show_team()

    def get_team_drivers(self):
        return self.database.get_drivers(self.team_id)

    def get_team_cars(self):
        return self.database.get_cars(self.team_id)

    def get_car_components(self, car):

        if car not in self.team.cars:
            raise ValueError("Car does not belong to this team.")

        return self.database.get_components(car.database_id)

