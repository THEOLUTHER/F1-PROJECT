from src.models.f1_team import F1Team
from src.models.driver import Driver
from src.models.car import Car


class F1TeamService:

    def __init__(self, team):
        if not isinstance(team, F1Team):
            raise TypeError("A valid F1Team object is required.")

        self.team = team

    def add_driver(self, name, number):
        driver = Driver(name, number)
        self.team.add_driver(driver)
        return driver

    def add_car(self, model):
        car = Car(model)
        self.team.add_car(car)
        return car

    def get_team(self):
        return self.team.show_team()
