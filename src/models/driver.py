class Driver:

    def __init__(self, name, number):
        if not name.strip():
            raise ValueError("Driver name cannot be empty.")

        if number <= 0:
            raise ValueError("Driver number must be positive.")

        self.name = name
        self.number = number
        self.__points = 0

    @property
    def points(self):
        return self.__points

    def update_points(self, points):
        if points < 0:
            raise ValueError("Points cannot be negative.")

        self.__points += points





















