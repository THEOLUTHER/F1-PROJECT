import pytest
from src.models.f1_team import F1Team
from src.models.driver import Driver
from src.models.car import Car


def test_team_creation():
    team = F1Team("Mercedes")
    assert team.name == "Mercedes"
    assert team.drivers == []
    assert team.cars == []


def test_add_driver():
    team = F1Team("Mercedes")
    driver = Driver("Lewis Hamilton", 44)
    team.add_driver(driver)
    assert len(team.drivers) == 1


def test_maximum_two_drivers():
    team = F1Team("Mercedes")
    team.add_driver(Driver("Lewis Hamilton", 44))
    team.add_driver(Driver("George Russell", 63))

    with pytest.raises(ValueError):
        team.add_driver(Driver("Another Driver", 10))


def test_duplicate_driver_number():
    team = F1Team("Mercedes")
    team.add_driver(Driver("Lewis Hamilton", 44))

    with pytest.raises(ValueError):
        team.add_driver(Driver("Another Driver", 44))


def test_add_car():
    team = F1Team("Mercedes")
    car = Car("Mercedes W16")
    team.add_car(car)
    assert len(team.cars) == 1


def test_maximum_two_cars():
    team = F1Team("Mercedes")
    team.add_car(Car("Mercedes W16"))
    team.add_car(Car("Mercedes W17"))

    with pytest.raises(ValueError):
        team.add_car(Car("Mercedes W18"))


def test_show_team():
    team = F1Team("Mercedes")
    driver = Driver("Lewis Hamilton", 44)
    car = Car("Mercedes W16")

    team.add_driver(driver)
    team.add_car(car)

    result = team.show_team()

    assert result["name"] == "Mercedes"
    assert result["drivers"] == [driver]
    assert result["cars"] == [car]


def test_empty_team_name():
    with pytest.raises(ValueError):
        F1Team("")
