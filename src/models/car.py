from src.models.component import Component


class Car:

    def __init__(self, model):
        if not model:
            raise ValueError("Car model cannot be empty.")

        self.model = model
        self.components = []

    def add_component(self, component):
        if not isinstance(component, Component):
            raise TypeError("Only Component objects can be added.")

        for item in self.components:
            if item.name == component.name:
                raise ValueError("Component already exists.")

        self.components.append(component)

    def check_car(self):
        if not self.components:
            return False

        for component in self.components:
            if not component.check_condition():
                return False

        return True
