
from src.models.f1_team import F1Team
from src.models.driver import Driver
from src.models.car import Car
from src.models.component import Component
from src.database.database import Database


class F1TeamService:

    def __init__(self, team, database):

        if not isinstance(team, F1Team):
            raise TypeError("A valid F1Team object is required.")

        if not isinstance(database, Database):
            raise TypeError("A valid Database object is required.")

        self.team = team
        self.database = database

        self.team_id = self.database.add_team(team.name)

    def add_driver(self, name, number):

        driver = Driver(name, number)

        self.team.add_driver(driver)

        self.database.add_driver(
            self.team_id,
            name,
            number
        )

        return driver

    def add_car(self, model):

        car = Car(model)

        self.team.add_car(car)

        car_id = self.database.add_car(
            self.team_id,
            model
        )

        car.database_id = car_id

        return car

    def add_component(self, car, name, condition):

        if not isinstance(car, Car):
            raise TypeError("A valid Car object is required.")

        if car not in self.team.cars:
            raise ValueError("Car does not belong to this team.")

        component = Component(name, condition)

        car.add_component(component)

        self.database.add_component(
            car.database_id,
            name,
            condition
        )

        return component

    def get_team(self):

        return self.team.show_team()

    def get_team_drivers(self):

        return self.database.get_drivers(self.team_id)

    def get_team_cars(self):

        return self.database.get_cars(self.team_id)

    def get_car_components(self, car):

        if not isinstance(car, Car):
            raise TypeError("A valid Car object is required.")

        if car not in self.team.cars:
            raise ValueError("Car does not belong to this team.")

        return self.database.get_components(car.database_id)


