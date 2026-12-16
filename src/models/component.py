class Component:

    def __init__(self, name, condition):

        if not name:
            raise ValueError("Component name cannot be empty.")

        if condition not in ["Good", "Damaged"]:
            raise ValueError("Invalid component condition.")

        self.name = name
        self.__condition = condition

    @property
    def condition(self):
        return self.__condition

    def check_condition(self):
        return self.__condition == "Good"

    def replace(self):
        self.__condition = "Good"
